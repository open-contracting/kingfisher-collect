import orjson
from scrapy.http import TextResponse
from scrapy.http.response.text import _UNSET


class JSONResponse(TextResponse):
    # https://github.com/scrapy/scrapy/blob/2.20.0/scrapy/http/response/text.py#L140-L156
    def json(self):
        if self._cached_decoded_json is _UNSET:
            self._cached_decoded_json = orjson.loads(self.body)
        return self._cached_decoded_json
