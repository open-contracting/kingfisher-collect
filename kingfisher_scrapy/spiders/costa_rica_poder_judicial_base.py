import codecs

from kingfisher_scrapy.base_spiders import PeriodicSpider
from kingfisher_scrapy.util import components


class CostaRicaPoderJudicialBase(PeriodicSpider):
    # BaseSpider
    date_format = "year"
    default_from_date = "2016"

    # PeriodicSpider
    # The bulk download documentation links to Azure for 2016-2020, and to its own domain for 2021 onward, which
    # returns HTTP 404. The files from 2021 onward are also on Azure, though undocumented.
    pattern = "https://pjcrdatosabiertos.blob.core.windows.net/datosabiertos/OpenContracting/{}.json"
    formatter = staticmethod(components(-1))

    @staticmethod
    def remove_bom(response):
        return response.replace(body=response.body.removeprefix(codecs.BOM_UTF8))

    def parse(self, response):
        yield from super().parse(self.remove_bom(response))
