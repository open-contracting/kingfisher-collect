from kingfisher_scrapy.base_spiders import PeriodicSpider
from kingfisher_scrapy.util import components


class CostaRicaPoderJudicialRecords(PeriodicSpider):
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

    name = "costa_rica_poder_judicial_records"

    # BaseSpider
    date_format = "year"
    default_from_date = "2016"
    skip_pluck = "Already covered (see code for details)"  # costa_rica_poder_judicial_releases

    # SimpleSpider
    data_type = "record_package"

    # PeriodicSpider
    # The portal lists these files, but its own download URLs return HTTP 404.
    pattern = "https://pjcrdatosabiertos.blob.core.windows.net/datosabiertos/OpenContracting/{}.json"
    formatter = staticmethod(components(-1))
