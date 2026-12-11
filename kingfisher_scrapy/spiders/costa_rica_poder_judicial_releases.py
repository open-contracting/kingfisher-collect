import orjson

from kingfisher_scrapy.spiders.costa_rica_poder_judicial_base import CostaRicaPoderJudicialBase
from kingfisher_scrapy.util import components


class CostaRicaPoderJudicialReleases(CostaRicaPoderJudicialBase):
    """
    Domain
      Poder Judicial de Costa Rica
    Caveats
      The bulk download documentation is inaccessible from some countries, though the data is accessible.
      It is known to work from: the United States of America.
    Spider arguments
      from_date
        Download only data from this year onward (YYYY format). Defaults to '2016'.
      until_date
        Download only data until this year (YYYY format). Defaults to the current year.
    Bulk download documentation
      https://datosabiertospj.poder-judicial.go.cr/dataset/estandar-de-datos-de-contrataciones-abiertas-ocds
    """

    name = "costa_rica_poder_judicial_releases"

    # BaseSpider
    validate_json = True  # https://github.com/open-contracting/kingfisher-collect/issues/876

    # SimpleSpider
    data_type = "release_package"

    # PeriodicSpider
    start_callback = "parse_list"

    def parse_list(self, response):
        # Each record has a single linked release, not an array.
        for record in orjson.loads(self.remove_bom(response).body)["records"]:
            yield self.build_request(record["releases"]["url"], formatter=components(-1))
