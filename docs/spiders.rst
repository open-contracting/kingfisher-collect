Spiders
=======

In Kingfisher Collect, there is one spider per data source. Each data source exposes its data in different ways, contains data from different years, and covers different stages of the contracting process.

.. _spider-metadata:

Spider metadata
---------------

Below, we provide some of this information (metadata) for each spider. The meaning of the metadata is:

.. list-table::
   :header-rows: 1

   * - Metadata
     - Description
   * - Domain
     - The name of the IT system, jurisdiction, agency or program that is publishing the data. Some spiders have the same domain, in which case the difference between them is indicated in the suffix to the spider's name:

       .. list-table::
          :header-rows: 1

          * - Suffix
            - Description
          * - ``_releases``
            - Downloads individual releases or release packages
          * - ``_records``
            - Downloads individual records or record packages
          * - ``_bulk``
            - The data source is bulk data
          * - ``_historical``
            - The data source is historical data

   * - Caveats
     - Any noteworthy API or dataset limitations.
   * - Spider arguments
     - The :ref:`spider-arguments` the spider supports.
   * - Environment variables
     - The environment variables required to run the spider. If a data source requires account registration, a link is provided. You can set environment variables as, for example:

       .. code-block:: bash

          env NAME1=VALUE1 NAME2=VALUE2 scrapy crawl spider_name
   * - API documentation
     - The URL of the API's documentation.
   * - Bulk download documentation
     - The URL of any bulk download documentation.
   * - Swagger API documentation
     - The URL of the API's documentation, using `Swagger <https://swagger.io>`__.
   * - API endpoints
     - If official API documentation is unavailable, we provide some brief documentation.

.. _spider-arguments:

Spider arguments
----------------

A spider's behavior can be changed by setting *spider arguments*:

.. code-block:: bash

   scrapy crawl spider_name -a NAME=VALUE

You can set multiple spider arguments:

.. code-block:: bash

   scrapy crawl spider_name -a from_date=2015-01-01 -a until_date=2019-12-31

All spiders support these arguments:

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Format
   * - ``sample``
     - Set the number of files and file items to download.
     - integer
   * - ``path``
     - Path components to append to each URL, if filters are implemented within the path. See also: :ref:`filter`.
     - string
   * - ``qs:*``
     - Query string parameters to append to each URL, for example: ``qs:parameter1=value1``. See also: :ref:`filter`.
     - string

.. note::

   If a source publishes release packages or record packages, the ``sample`` argument refers to the number of packages to download. 
 
   However, if a source publishes files that either:
 
   - Contain multiple release packages or record packages
   - Contain multiple releases or records that are not within a package

   Each file will be split into multiple file items. In this case, the ``sample`` argument refers to the number of file items (packages, releases or records) to download.

Some spiders support these arguments:

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Format
   * - ``from_date``
     - Download data from this date onward. The spider might describe specific semantics (e.g. the relevant date is the date the contract was signed). Otherwise, the relevant date is the release date.
     - See spider
   * - ``until_date``
     - Download data until this date. The spider might describe specific semantics (e.g. the relevant date is the date the contract was signed). Otherwise, the relevant date is the release date.
     - See spider
   * - ``portal``
     - Download data from this portal.
     - See spider
   * - ``publisher``
     - Download data by this publisher.
     - See spider
   * - ``system``
     - Download data from this system.
     - See spider

Available data sources by country
---------------------------------

.. Do not edit past this line. Instead, run: `scrapy updatedocs`

Argentina
~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.argentina_mendoza_province_bulk.ArgentinaMendozaProvinceBulk
   :no-members:

.. code-block:: bash

   scrapy crawl argentina_mendoza_province_bulk

Armenia
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.armenia.Armenia
   :no-members:

.. code-block:: bash

   scrapy crawl armenia

Australia
~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.australia.Australia
   :no-members:

.. code-block:: bash

   scrapy crawl australia

Brazil
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.brazil_compras.BrazilCompras
   :no-members:

.. code-block:: bash

   scrapy crawl brazil_compras

.. autoclass:: kingfisher_scrapy.spiders.brazil_medicamentos_transparentes.BrazilMedicamentosTransparentes
   :no-members:

.. code-block:: bash

   scrapy crawl brazil_medicamentos_transparentes

Bulgaria
~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.bulgaria.Bulgaria
   :no-members:

.. code-block:: bash

   scrapy crawl bulgaria

Canada
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.canada_buyandsell.CanadaBuyandsell
   :no-members:

.. code-block:: bash

   scrapy crawl canada_buyandsell

.. autoclass:: kingfisher_scrapy.spiders.canada_quebec.CanadaQuebec
   :no-members:

.. code-block:: bash

   scrapy crawl canada_quebec

Chile
~~~~~

.. autoclass:: kingfisher_scrapy.spiders.chile_compra_api_records.ChileCompraAPIRecords
   :no-members:

.. code-block:: bash

   scrapy crawl chile_compra_api_records

.. autoclass:: kingfisher_scrapy.spiders.chile_compra_api_releases.ChileCompraAPIReleases
   :no-members:

.. code-block:: bash

   scrapy crawl chile_compra_api_releases

.. autoclass:: kingfisher_scrapy.spiders.chile_compra_bulk.ChileCompraBulk
   :no-members:

.. code-block:: bash

   scrapy crawl chile_compra_bulk

Colombia
~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.colombia_ani_records.ColombiaANIRecords
   :no-members:

.. code-block:: bash

   scrapy crawl colombia_ani_records

Costa Rica
~~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.costa_rica_poder_judicial_records.CostaRicaPoderJudicialRecords
   :no-members:

.. code-block:: bash

   scrapy crawl costa_rica_poder_judicial_records

.. autoclass:: kingfisher_scrapy.spiders.costa_rica_poder_judicial_releases.CostaRicaPoderJudicialReleases
   :no-members:

.. code-block:: bash

   scrapy crawl costa_rica_poder_judicial_releases

Croatia
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.croatia.Croatia
   :no-members:

.. code-block:: bash

   scrapy crawl croatia

Dominican Republic
~~~~~~~~~~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.dominican_republic_api.DominicanRepublicAPI
   :no-members:

.. code-block:: bash

   scrapy crawl dominican_republic_api

Ecuador
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.ecuador_sercop_api.EcuadorSERCOPAPI
   :no-members:

.. code-block:: bash

   scrapy crawl ecuador_sercop_api

.. autoclass:: kingfisher_scrapy.spiders.ecuador_sercop_bulk.EcuadorSERCOPBulk
   :no-members:

.. code-block:: bash

   scrapy crawl ecuador_sercop_bulk

France
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.france.France
   :no-members:

.. code-block:: bash

   scrapy crawl france

Georgia
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.georgia_opendata.GeorgiaOpendata
   :no-members:

.. code-block:: bash

   scrapy crawl georgia_opendata

.. autoclass:: kingfisher_scrapy.spiders.georgia_records.GeorgiaRecords
   :no-members:

.. code-block:: bash

   scrapy crawl georgia_records

.. autoclass:: kingfisher_scrapy.spiders.georgia_releases.GeorgiaReleases
   :no-members:

.. code-block:: bash

   scrapy crawl georgia_releases

Germany
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.germany.Germany
   :no-members:

.. code-block:: bash

   scrapy crawl germany

Ghana
~~~~~

.. autoclass:: kingfisher_scrapy.spiders.ghana.Ghana
   :no-members:

.. code-block:: bash

   scrapy crawl ghana

Greece
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.greece_diavgis.GreeceDiavgis
   :no-members:

.. code-block:: bash

   scrapy crawl greece_diavgis

Guatemala
~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.guatemala_bulk.GuatemalaBulk
   :no-members:

.. code-block:: bash

   scrapy crawl guatemala_bulk

Honduras
~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.honduras_oncae.HondurasONCAE
   :no-members:

.. code-block:: bash

   scrapy crawl honduras_oncae

.. autoclass:: kingfisher_scrapy.spiders.honduras_portal_api_records.HondurasPortalAPIRecords
   :no-members:

.. code-block:: bash

   scrapy crawl honduras_portal_api_records

.. autoclass:: kingfisher_scrapy.spiders.honduras_portal_api_releases.HondurasPortalAPIReleases
   :no-members:

.. code-block:: bash

   scrapy crawl honduras_portal_api_releases

.. autoclass:: kingfisher_scrapy.spiders.honduras_portal_bulk.HondurasPortalBulk
   :no-members:

.. code-block:: bash

   scrapy crawl honduras_portal_bulk

.. autoclass:: kingfisher_scrapy.spiders.honduras_sefin_api.HondurasSEFINAPI
   :no-members:

.. code-block:: bash

   scrapy crawl honduras_sefin_api

.. autoclass:: kingfisher_scrapy.spiders.honduras_sefin_bulk.HondurasSEFINBulk
   :no-members:

.. code-block:: bash

   scrapy crawl honduras_sefin_bulk

India
~~~~~

.. autoclass:: kingfisher_scrapy.spiders.india_assam_civic_data_lab.IndiaAssamCivicDataLab
   :no-members:

.. code-block:: bash

   scrapy crawl india_assam_civic_data_lab

.. autoclass:: kingfisher_scrapy.spiders.india_himachal_pradesh_civic_data_lab.IndiaHimachalPradeshCivicDataLab
   :no-members:

.. code-block:: bash

   scrapy crawl india_himachal_pradesh_civic_data_lab

Indonesia
~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.indonesia_opentender.IndonesiaOpentender
   :no-members:

.. code-block:: bash

   scrapy crawl indonesia_opentender

Italy
~~~~~

.. autoclass:: kingfisher_scrapy.spiders.italy_anac.ItalyANAC
   :no-members:

.. code-block:: bash

   scrapy crawl italy_anac

Kenya
~~~~~

.. autoclass:: kingfisher_scrapy.spiders.kenya_ppra.KenyaPPRA
   :no-members:

.. code-block:: bash

   scrapy crawl kenya_ppra

Kosovo
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.kosovo.Kosovo
   :no-members:

.. code-block:: bash

   scrapy crawl kosovo

Liberia
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.liberia_records.LiberiaRecords
   :no-members:

.. code-block:: bash

   scrapy crawl liberia_records

.. autoclass:: kingfisher_scrapy.spiders.liberia_releases.LiberiaReleases
   :no-members:

.. code-block:: bash

   scrapy crawl liberia_releases

Malawi
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.malawi_records.MalawiRecords
   :no-members:

.. code-block:: bash

   scrapy crawl malawi_records

.. autoclass:: kingfisher_scrapy.spiders.malawi_releases.MalawiReleases
   :no-members:

.. code-block:: bash

   scrapy crawl malawi_releases

Malta
~~~~~

.. autoclass:: kingfisher_scrapy.spiders.malta.Malta
   :no-members:

.. code-block:: bash

   scrapy crawl malta

Mexico
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.mexico_aguascalientes_plataforma_digital_estatal.MexicoAguascalientesPlataformaDigitalEstatal
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_aguascalientes_plataforma_digital_estatal

.. autoclass:: kingfisher_scrapy.spiders.mexico_aguascalientes_sesea_plataforma_digital_nacional.MexicoAguascalientesSESEAPlataformaDigitalNacional
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_aguascalientes_sesea_plataforma_digital_nacional

.. autoclass:: kingfisher_scrapy.spiders.mexico_guadalajara.MexicoGuadalajara
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_guadalajara

.. autoclass:: kingfisher_scrapy.spiders.mexico_jalisco_sesaj.MexicoJaliscoSESAJ
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_jalisco_sesaj

.. autoclass:: kingfisher_scrapy.spiders.mexico_mexico_city_infocdmx.MexicoMexicoCityINFOCDMX
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_mexico_city_infocdmx

.. autoclass:: kingfisher_scrapy.spiders.mexico_mexico_state_sesaemm_plataforma_digital_nacional.MexicoMexicoStateSESAEMMPlataformaDigitalNacional
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_mexico_state_sesaemm_plataforma_digital_nacional

.. autoclass:: kingfisher_scrapy.spiders.mexico_michoacan_sesea_plataforma_digital_nacional.MexicoMichoacanSESEAPlataformaDigitalNacional
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_michoacan_sesea_plataforma_digital_nacional

.. autoclass:: kingfisher_scrapy.spiders.mexico_nuevo_leon.MexicoNuevoLeon
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_nuevo_leon

.. autoclass:: kingfisher_scrapy.spiders.mexico_nuevo_leon_infra_abierta_records.MexicoNuevoLeonInfraAbiertaRecords
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_nuevo_leon_infra_abierta_records

.. autoclass:: kingfisher_scrapy.spiders.mexico_nuevo_leon_infra_abierta_releases.MexicoNuevoLeonInfraAbiertaReleases
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_nuevo_leon_infra_abierta_releases

.. autoclass:: kingfisher_scrapy.spiders.mexico_puebla_state_seseap_plataforma_digital_nacional.MexicoPueblaStateSESEAPPlataformaDigitalNacional
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_puebla_state_seseap_plataforma_digital_nacional

.. autoclass:: kingfisher_scrapy.spiders.mexico_quien_es_quien_releases.MexicoQuienEsQuienReleases
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_quien_es_quien_releases

.. autoclass:: kingfisher_scrapy.spiders.mexico_quintana_roo_sesaeqroo_plataforma_digital_nacional.MexicoQuintanaRooSESAEQROOPlataformaDigitalNacional
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_quintana_roo_sesaeqroo_plataforma_digital_nacional

.. autoclass:: kingfisher_scrapy.spiders.mexico_shcp_plataforma_digital_nacional.MexicoSHCPPlataformaDigitalNacional
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_shcp_plataforma_digital_nacional

.. autoclass:: kingfisher_scrapy.spiders.mexico_veracruz_state_sesea_plataforma_digital_nacional.MexicoVeracruzStateSESEAPlataformaDigitalNacional
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_veracruz_state_sesea_plataforma_digital_nacional

.. autoclass:: kingfisher_scrapy.spiders.mexico_yucatan_inaip.MexicoYucatanINAIP
   :no-members:

.. code-block:: bash

   scrapy crawl mexico_yucatan_inaip

Moldova
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.moldova.Moldova
   :no-members:

.. code-block:: bash

   scrapy crawl moldova

Nepal
~~~~~

.. autoclass:: kingfisher_scrapy.spiders.nepal_dhangadhi.NepalDhangadhi
   :no-members:

.. code-block:: bash

   scrapy crawl nepal_dhangadhi

Netherlands
~~~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.netherlands.Netherlands
   :no-members:

.. code-block:: bash

   scrapy crawl netherlands

Nigeria
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.nigeria_anambra_state.NigeriaAnambraState
   :no-members:

.. code-block:: bash

   scrapy crawl nigeria_anambra_state

.. autoclass:: kingfisher_scrapy.spiders.nigeria_ekiti_state.NigeriaEkitiState
   :no-members:

.. code-block:: bash

   scrapy crawl nigeria_ekiti_state

.. autoclass:: kingfisher_scrapy.spiders.nigeria_osun_state.NigeriaOsunState
   :no-members:

.. code-block:: bash

   scrapy crawl nigeria_osun_state

.. autoclass:: kingfisher_scrapy.spiders.nigeria_portal.NigeriaPortal
   :no-members:

.. code-block:: bash

   scrapy crawl nigeria_portal

.. autoclass:: kingfisher_scrapy.spiders.nigeria_taraba_state.NigeriaTarabaState
   :no-members:

.. code-block:: bash

   scrapy crawl nigeria_taraba_state

Paraguay
~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.paraguay_dncp_records.ParaguayDNCPRecords
   :no-members:

.. code-block:: bash

   env KINGFISHER_PARAGUAY_DNCP_REQUEST_TOKEN=... scrapy crawl paraguay_dncp_records

.. autoclass:: kingfisher_scrapy.spiders.paraguay_dncp_releases.ParaguayDNCPReleases
   :no-members:

.. code-block:: bash

   env KINGFISHER_PARAGUAY_DNCP_REQUEST_TOKEN=... scrapy crawl paraguay_dncp_releases

.. autoclass:: kingfisher_scrapy.spiders.paraguay_hacienda.ParaguayHacienda
   :no-members:

.. code-block:: bash

   env KINGFISHER_PARAGUAY_HACIENDA_REQUEST_TOKEN=... KINGFISHER_PARAGUAY_HACIENDA_CLIENT_SECRET=... scrapy crawl paraguay_hacienda

Peru
~~~~

.. autoclass:: kingfisher_scrapy.spiders.peru_compras_bulk.PeruComprasBulk
   :no-members:

.. code-block:: bash

   scrapy crawl peru_compras_bulk

.. autoclass:: kingfisher_scrapy.spiders.peru_oece_api_records.PeruOECEAPIRecords
   :no-members:

.. code-block:: bash

   scrapy crawl peru_oece_api_records

.. autoclass:: kingfisher_scrapy.spiders.peru_oece_api_releases.PeruOECEAPIReleases
   :no-members:

.. code-block:: bash

   scrapy crawl peru_oece_api_releases

.. autoclass:: kingfisher_scrapy.spiders.peru_oece_bulk.PeruOECEBulk
   :no-members:

.. code-block:: bash

   scrapy crawl peru_oece_bulk

Romania
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.romania_ministry_of_justice.RomaniaMinistryOfJustice
   :no-members:

.. code-block:: bash

   scrapy crawl romania_ministry_of_justice

Rwanda
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.rwanda_api.RwandaAPI
   :no-members:

.. code-block:: bash

   scrapy crawl rwanda_api

.. autoclass:: kingfisher_scrapy.spiders.rwanda_bulk.RwandaBulk
   :no-members:

.. code-block:: bash

   scrapy crawl rwanda_bulk

South Africa
~~~~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.south_africa_national_treasury_api.SouthAfricaNationalTreasuryAPI
   :no-members:

.. code-block:: bash

   scrapy crawl south_africa_national_treasury_api

Spain
~~~~~

.. autoclass:: kingfisher_scrapy.spiders.spain_zaragoza.SpainZaragoza
   :no-members:

.. code-block:: bash

   scrapy crawl spain_zaragoza

Taiwan
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.taiwan_aac.TaiwanAAC
   :no-members:

.. code-block:: bash

   scrapy crawl taiwan_aac

Tanzania
~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.tanzania_api_records.TanzaniaAPIRecords
   :no-members:

.. code-block:: bash

   scrapy crawl tanzania_api_records

.. autoclass:: kingfisher_scrapy.spiders.tanzania_api_releases.TanzaniaAPIReleases
   :no-members:

.. code-block:: bash

   scrapy crawl tanzania_api_releases

.. autoclass:: kingfisher_scrapy.spiders.tanzania_bulk_records.TanzaniaBulkRecords
   :no-members:

.. code-block:: bash

   scrapy crawl tanzania_bulk_records

.. autoclass:: kingfisher_scrapy.spiders.tanzania_bulk_releases.TanzaniaBulkReleases
   :no-members:

.. code-block:: bash

   scrapy crawl tanzania_bulk_releases

Thailand
~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.thailand_bangkok.ThailandBangkok
   :no-members:

.. code-block:: bash

   scrapy crawl thailand_bangkok

Uganda
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.uganda_releases.UgandaReleases
   :no-members:

.. code-block:: bash

   scrapy crawl uganda_releases

Ukraine
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.ukraine.Ukraine
   :no-members:

.. code-block:: bash

   scrapy crawl ukraine

United Kingdom
~~~~~~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.united_kingdom_contracts_finder_records.UnitedKingdomContractsFinderRecords
   :no-members:

.. code-block:: bash

   scrapy crawl united_kingdom_contracts_finder_records

.. autoclass:: kingfisher_scrapy.spiders.united_kingdom_contracts_finder_releases.UnitedKingdomContractsFinderReleases
   :no-members:

.. code-block:: bash

   scrapy crawl united_kingdom_contracts_finder_releases

.. autoclass:: kingfisher_scrapy.spiders.united_kingdom_fts.UnitedKingdomFTS
   :no-members:

.. code-block:: bash

   scrapy crawl united_kingdom_fts

.. autoclass:: kingfisher_scrapy.spiders.united_kingdom_scotland.UnitedKingdomScotland
   :no-members:

.. code-block:: bash

   scrapy crawl united_kingdom_scotland

United States
~~~~~~~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.united_states_portland.UnitedStatesPortland
   :no-members:

.. code-block:: bash

   scrapy crawl united_states_portland

Uruguay
~~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.uruguay_historical.UruguayHistorical
   :no-members:

.. code-block:: bash

   scrapy crawl uruguay_historical

.. autoclass:: kingfisher_scrapy.spiders.uruguay_records.UruguayRecords
   :no-members:

.. code-block:: bash

   scrapy crawl uruguay_records

.. autoclass:: kingfisher_scrapy.spiders.uruguay_releases.UruguayReleases
   :no-members:

.. code-block:: bash

   scrapy crawl uruguay_releases

Zambia
~~~~~~

.. autoclass:: kingfisher_scrapy.spiders.zambia.Zambia
   :no-members:

.. code-block:: bash

   scrapy crawl zambia
