import codecs

from kingfisher_scrapy.base_spiders import PeriodicSpider
from kingfisher_scrapy.util import components


class CostaRicaPoderJudicialBase(PeriodicSpider):
    # BaseSpider
    date_format = "year"
    default_from_date = "2016"

    # PeriodicSpider
    # The bulk download documentation's links for 2021 onward return HTTP 404, but Azure has all years.
    pattern = "https://pjcrdatosabiertos.blob.core.windows.net/datosabiertos/OpenContracting/{}.json"
    formatter = staticmethod(components(-1))

    @staticmethod
    def remove_bom(response):
        return response.replace(body=response.body.removeprefix(codecs.BOM_UTF8))

    def parse(self, response):
        yield from super().parse(self.remove_bom(response))
