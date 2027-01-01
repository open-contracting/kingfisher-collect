import pytest

from kingfisher_scrapy.spiders.uganda_releases import UgandaReleases
from tests import response_fixture, spider_with_crawler


@pytest.mark.parametrize(("status", "polls"), [("queued", 1), ("processing", 2)])
def test_parse_status_poll(status, polls):
    spider = spider_with_crawler(UgandaReleases)
    # Scrapy consumes the "delay" key, leaving "delayed", and sets "download_latency".
    response = response_fixture(
        meta={"file_name": "2024.json", "delayed": [30], "download_latency": 0.1, "polls": polls - 1},
        body=f'{{"status": "{status}"}}'.encode(),
    )

    request = next(spider.parse_status(response))

    assert request.url == response.request.url
    assert request.callback == spider.parse_status
    assert request.dont_filter is True
    assert request.meta == {"file_name": "2024.json", "polls": polls, "delay": 30}
