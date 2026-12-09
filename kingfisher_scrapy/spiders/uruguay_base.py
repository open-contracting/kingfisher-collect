from abc import abstractmethod

from kingfisher_scrapy.base_spiders import PeriodicSpider
from kingfisher_scrapy.util import components


class UruguayBase(PeriodicSpider):
    custom_settings = {
        # The server rejects user agents that contain "scrapy", and browser user agents.
        "USER_AGENT": "kingfisher_collect (+http://www.open-contracting.org)",
    }

    # BaseSpider
    date_format = "year-month"
    default_from_date = "2017-11"

    # PeriodicSpider
    pattern = "https://comprasestatales.gub.uy/ocds/rss/{0:%Y}/{0:%m}"
    formatter = staticmethod(components(-2))  # year-month
    start_callback = "parse_list"

    @abstractmethod
    def parse_list(self, response):
        pass
