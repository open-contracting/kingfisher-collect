import logging
import os.path
import re
import sys
from collections import defaultdict
from fnmatch import fnmatch
from textwrap import dedent

import requests
from scrapy.commands import ScrapyCommand
from scrapy.exceptions import NotSupported
from scrapy.utils.misc import walk_modules_iter
from scrapy.utils.spider import iter_spider_classes

from kingfisher_scrapy.base_spiders import PeriodicSpider

logger = logging.getLogger(__name__)

word_boundary_re = re.compile(
    r"""
    (?<=[a-z])(?=[A-Z])
    |(?<=.)(?=[A-Z][a-z])
    |(?<=EcuadorSERCOP)
    |(?<=HondurasSEFIN)
    |(?<=PeruOECE)
    """,
    flags=re.VERBOSE,
)

spider_re = re.compile(r"\b([a-z]+(?:(?:_[a-z*]+)+|(?=:)))")
month_re = re.compile(r"\((\d{4}-\d{2})\)$")
year_re = re.compile(r"20\d\d\.\Z")


def _get(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def _freezable(publication):
    return publication and publication["retrieval_frequency"] != "NEVER" and not publication["frozen"]


class CheckAll(ScrapyCommand):
    def short_desc(self):
        return "Check that spiders are documented and well-implemented"

    def run(self, args, opts):
        level = getattr(logging, self.settings["LOG_LEVEL"])

        try:
            issues = _get(
                "https://api.github.com/repos/open-contracting/kingfisher-collect/issues?labels=unavailable&per_page=100"
            )
            publications = _get("https://data.open-contracting.org/publications.json")
        except requests.RequestException:  # pre-commit.ci blocks network connections
            issues = {}
            publications = {}

        publications = {publication["source_id"]: publication for publication in publications}
        source_ids_used = set(publications)

        modules = list(walk_modules_iter("kingfisher_scrapy.spiders"))

        # Issues about a base class also apply to its subclasses.
        ancestors = {}
        for module in modules:
            for cls in iter_spider_classes(module):
                ancestors[module.__name__.rsplit(".", 1)[-1]] = {
                    klass.__module__.rsplit(".", 1)[-1]
                    for klass in cls.__mro__
                    if klass.__module__.startswith("kingfisher_scrapy.spiders.")
                }

        with_issues = defaultdict(list)
        for issue in issues:
            patterns = spider_re.findall(issue["title"])
            for source_id in ancestors.keys() | publications.keys():
                names = ancestors.get(source_id, {source_id})
                if any(fnmatch(name, pattern) for name in names for pattern in patterns):
                    with_issues[source_id].append(issue)

        # Perform issue checks before copying publications for "Caveats" check.
        for source_id, source_issues in with_issues.items():
            publication = publications.get(source_id)
            if _freezable(publication):
                logger.error("publication has issues but is not frozen: %s", source_id)
            if publication and (retrieved := publication["last_retrieved"]):
                for issue in source_issues:
                    if (match := month_re.search(issue["title"])) and retrieved[:7] > match[1]:
                        logger.error(
                            "publication succeeded on %s, after issue #%d (%s): %s",
                            retrieved,
                            issue["number"],
                            match[1],
                            source_id,
                        )

        for source_id, publication in list(publications.items()):
            if (
                not args  # this check is inappropriate within the pre-commit hook
                and publication["frozen"]
                and source_id not in with_issues
            ):
                logger.error("publication has no issues but is frozen: %s", source_id)

            # Copy publications for *_releases/*_records pairs of spiders.
            if source_id.endswith("_releases"):
                publications[f"{source_id[:-9]}_records"] = publication
            elif source_id.endswith("_records"):
                publications[f"{source_id[:-8]}_releases"] = publication

        has_output = False
        source_ids_available = set()
        for module in modules:
            if not args or os.path.relpath(module.__file__) in args:
                source_id = module.__name__.rsplit(".", 1)[-1]
                for cls in iter_spider_classes(module):
                    source_ids_available.add(source_id)
                    checker = Checker(module, cls, publications.get(source_id, {}), level)
                    checker.check()
                    has_output |= checker.has_output

        if not args:  # this check is inappropriate within the pre-commit hook
            lapsed = []
            for source_id in source_ids_used:
                retrieved = publications[source_id]["retrieval_frequency"] != "NEVER"
                available = source_id in source_ids_available
                # "If the publication is no longer updated, or the spider is removed from Kingfisher Collect, set the
                # retrieval frequency to NEVER, instead of freezing the publication".
                # https://ocp-data-registry.readthedocs.io/en/latest/admin/siteadmin.html#freeze-or-unpublish-a-publication
                if retrieved and not available:
                    logger.error("publication with no spider must set retrieval_frequency=NEVER: %s", source_id)
                # If a publication is not retrieved and has a spider, manually test whether the spider works.
                if not retrieved and available:
                    lapsed.append(source_id)

            command = "scrapy crawlall --sample 1 --loglevel=ERROR"
            logger.warning("Test lapsed spiders: %s %s", command, " ".join(lapsed))

            unregistered = sorted(source_ids_available - source_ids_used)
            logger.warning("Test unregistered spiders: %s %s", command, " ".join(unregistered))

        if has_output:
            sys.exit(1)


class Checker:
    # Add more terms as needed.
    known_terms = [
        "Domain",
        "Caveats",
        "Spider arguments",
        "Environment variables",
        "API documentation",
        "Bulk download documentation",
        "Swagger API documentation",
        "API endpoints",
    ]

    ########
    # NOTE #
    ########
    #
    # If you need to change this list, remember to update `spiders.rst` and `ScrapyLogFile.is_complete()` in:
    # https://github.com/open-contracting/scrapy-log-analyzer/blob/main/scrapyloganalyzer/__init__.py
    #
    # Add more spider arguments as needed.
    known_spider_arguments = [
        "from_date",
        "until_date",
        "portal",
        "publisher",
        "system",
        "sample",
        "path",
        "qs:",
    ]

    conditional_spider_arguments = {
        "available_publishers": "publisher",
        "available_systems": "system",
    }

    def __init__(self, module, cls, publication, level):
        self.module = module
        self.cls = cls
        self.publication = publication
        self.level = level

        #: Whether the check() call produced output.
        self.has_output = False

    def log(self, level, message, *args):
        if getattr(logging, level.upper()) >= self.level:
            self.has_output = True
        getattr(logger, level)(f"%s.%s: {message}", self.module.__name__, self.cls.__name__, *args)

    def check(self):
        class_name = self.cls.__name__
        docstring = self.cls.__doc__

        basename = os.path.splitext(os.path.basename(self.module.__file__))[0]
        expected_basename = re.sub(word_boundary_re, "_", class_name).lower()

        if basename != expected_basename:
            self.log("error", "class %s and file %s (%s) do not match", class_name, basename, expected_basename)

        if self.cls.name != basename:
            self.log("error", "spider name %s and file name %s do not match", self.cls.name, basename)

        if not docstring:
            self.log("error", "missing docstring")
            return

        # docutils doesn't provide a Document Object Model (DOM) for navigating nodes in reStructured Text, so we use
        # regular expressions instead.
        docstring = dedent(docstring)

        # Spider metadata

        terms = dict(re.findall(r"^(\S.+)\n  (.+)", docstring, re.MULTILINE))

        self.check_list(terms, self.known_terms, "terms")

        if "Domain" not in terms:
            self.log("error", 'missing term: "Domain"')

        retrieval_frequency = self.publication.get("retrieval_frequency")
        if retrieval_frequency == "NEVER" and not year_re.search(terms.get("Caveats", "")):
            self.log("error", 'missing "Caveats" term for publication that has ended')
        elif retrieval_frequency not in (None, "NEVER") and year_re.search(terms.get("Caveats", "")):
            self.log("error", 'unexpected "Caveats" term for publication that has not ended')

        # Spider arguments

        section = re.search(r"^Spider arguments\n(.+?)(?:^\S|\Z)", docstring, re.MULTILINE | re.DOTALL)
        if section:
            matches = re.findall(r"^(\S.+)((?:\n  .+)+)", dedent(section[1]), re.MULTILINE)
            spider_arguments = {k: v.strip() for k, v in matches}
        else:
            spider_arguments = {}

        self.check_list(spider_arguments, self.known_spider_arguments, "spider arguments")

        if "sample" in spider_arguments:
            self.log("error", 'unexpected "sample" spider argument (document it globally)')

        expected_spider_arguments = set()
        if PeriodicSpider in self.cls.__bases__:
            expected_spider_arguments.update({"from_date", "until_date"})
        elif self.cls.date_required:
            expected_spider_arguments.update({"from_date", "until_date"})
            # Ukraine requires a date, but only supports from_date.
            if self.cls.__name__ == "Ukraine":
                expected_spider_arguments.remove("until_date")

        for spider_argument in expected_spider_arguments:
            if spider_argument not in spider_arguments:
                self.log("warning", 'missing "%s" spider argument documentation', spider_argument)

        for cls_attribute, spider_argument in self.conditional_spider_arguments.items():
            if hasattr(self.cls, cls_attribute) and spider_argument not in spider_arguments:
                self.log("warning", 'missing "%s" spider argument (%s is set)', spider_argument, cls_attribute)
            if not hasattr(self.cls, cls_attribute) and spider_argument in spider_arguments:
                self.log("warning", 'unexpected "%s" spider argument (%s is not set)', spider_argument, cls_attribute)

        def default_from_date(cls):
            return repr(getattr(cls, "default_from_date", None))

        self.check_date_spider_argument(
            "from_date",
            spider_arguments,
            default_from_date,
            "Download only data from this {period} onward ({format} format).",
        )

        def default_until_date(cls):
            if hasattr(cls, "default_until_date"):
                return f"'{cls.default_until_date}'"
            match cls.date_format:
                case "datetime":
                    return "now"
                case "date":
                    return "today"
                case "year-month":
                    return "the current month"
                case "year":
                    return "the current year"
                case _:
                    return None

        self.check_date_spider_argument(
            "until_date",
            spider_arguments,
            default_until_date,
            "Download only data until this {period} ({format} format).",
        )

    def check_list(self, items, known_items, name):
        items = list(items)

        for item in known_items:
            if items and items[0] == item:
                items.pop(0)

        unexpected = set(items) - set(known_items)
        if unexpected:
            self.log("error", "unexpected %s: %s", name, ", ".join(unexpected))

        disordered = set(items) & set(known_items)
        if disordered:
            self.log("error", "out-of-order %s: %s", name, ", ".join(disordered))

    def check_date_spider_argument(self, spider_argument, spider_arguments, default, format_string):
        if spider_argument in spider_arguments:
            # These classes are known to have more specific semantics.
            level = "info" if self.cls.__name__ in {"Kosovo", "UgandaReleases", "Ukraine"} else "warning"

            if self.cls.date_required:
                format_string += " Defaults to {default}."
            elif spider_argument == "from_date" and "until_date" in spider_arguments:
                format_string += "\n  If ``until_date`` is provided, defaults to {default}."
            elif spider_argument == "until_date" and "from_date" in spider_arguments:
                format_string += "\n  If ``from_date`` is provided, defaults to {default}."

            if self.cls.date_format == "datetime":
                period = "time"
                format_ = "YYYY-MM-DDThh:mm:ss"
            elif self.cls.date_format == "date":
                period = "date"
                format_ = "YYYY-MM-DD"
            elif self.cls.date_format == "year-month":
                period = "month"
                format_ = "YYYY-MM"
            elif self.cls.date_format == "year":
                period = "year"
                format_ = "YYYY"
            else:
                raise NotSupported(f'checkall: date_format "{self.cls.date_format}" not implemented')

            expected = format_string.format(period=period, format=format_, default=default(self.cls))
            if spider_arguments[spider_argument] != expected:
                self.log(level, "\n%r !=\n%r", spider_arguments[spider_argument], expected)
