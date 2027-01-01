from kingfisher_scrapy.base_spiders import BaseSpider


class SimpleSpider(BaseSpider):
    """
    Most spiders can inherit from this class.

    It assumes all responses have the same data type.

    #. Inherit from ``SimpleSpider``
    #. Set a ``data_type`` class attribute to the data type of the responses
    #. Write a ``start()`` method (and any intermediate callbacks) to send requests

    .. code-block:: python

        from kingfisher_scrapy.base_spiders import SimpleSpider
        from kingfisher_scrapy.util import components

        class MySpider(SimpleSpider):
            name = 'my_spider'

            # SimpleSpider
            data_type = 'release_package'

            async def start(self):
                yield self.build_request('https://example.com/files/2024.json', formatter=components(-1))
    """

    def parse(self, response):
        yield self.build_file_from_response(response, data_type=self.data_type)
