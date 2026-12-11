from kingfisher_scrapy.spiders.costa_rica_poder_judicial_base import CostaRicaPoderJudicialBase


class CostaRicaPoderJudicialRecords(CostaRicaPoderJudicialBase):
    """
    Domain
      Poder Judicial de Costa Rica
    Caveats
      The records don't conform to OCDS: each record's ``releases`` is a single linked release (not an array), whose
      ``tag`` is a string (not an array).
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
    skip_pluck = "Already covered (see code for details)"  # costa_rica_poder_judicial_releases

    # SimpleSpider
    data_type = "record_package"
