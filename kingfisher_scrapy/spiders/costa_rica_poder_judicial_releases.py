from kingfisher_scrapy.base_spiders import CompressedFileSpider
from kingfisher_scrapy.util import components


class CostaRicaPoderJudicialReleases(CompressedFileSpider):
    """
    Domain
      Poder Judicial de Costa Rica
    Caveats
      This dataset was last updated by the publisher in January 2024. For current data, use
      costa_rica_poder_judicial_records.
      The bulk download documentation is inaccessible from some countries, though the data is accessible.
      It is known to work from: the United States of America.
    Bulk download documentation
      https://datosabiertospj.poder-judicial.go.cr/dataset/estandar-de-datos-de-contrataciones-abiertas-ocds
    """

    name = "costa_rica_poder_judicial_releases"

    # BaseSpider
    validate_json = True  # https://github.com/open-contracting/kingfisher-collect/issues/876

    # SimpleSpider
    data_type = "release_package"

    # CompressedFileSpider
    # The ZIP file contains release packages and record packages. The filenames of release packages contain "-".
    file_name_must_contain = "-"

    async def start(self):
        yield self.build_request(
            "https://pjcrdatosabiertos.blob.core.windows.net/datosabiertos/OpenContracting/ocds-fnha3a-FULL.zip",
            formatter=components(-1),
        )
