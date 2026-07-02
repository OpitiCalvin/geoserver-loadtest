import random
from app.scenarios.base import ScenarioBase
from app.core.wmts_request import build_wmts_url


class CacheHitScenario(ScenarioBase):
    def __init__(self, user, cached_tiles, layer):
        super().__init__(user)
        self.cached_tiles = cached_tiles
        self.layer = layer

    def execute(self):
        tile = random.choice(self.cached_tiles)
        url = build_wmts_url(self.layer, tile)

        self.user.client.get(url)
