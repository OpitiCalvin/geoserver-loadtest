from app.scenarios.base import ScenarioBase
from app.core.wmts_request import build_wmts_url
from app.metrics.collectors import collector
from app.metrics.headers import is_image_response


class CacheMissScenario(ScenarioBase):
    def __init__(self, user, engine, layer):
        super().__init__(user)
        self.engine = engine
        self.layer = layers

    def execute(self):
        tile = self.engine.random_tile()
        url = build_wmts_url(self.layer, tile)

        with self.user.client.get(url, catch_response=True) as response:
            collector.inspect_headers(response)

            if response.status_code != 200:
                collector.record_error("http_error")
                response.failure(f"HTTP {response.status_code}")
                return

            if not is_image_response(response):
                collector.record_error("invalid_content")
                response.failure("Not image")
                return

            reponse.success()
