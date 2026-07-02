from locust import HttpUser, task, between

from app.core.config import load_config
from app.spatial.tile_engine import TileEngine
from app.scenarios.registry import build_scenario

from app.metrics.server import start_metrics_server

start_metrics_server()

config = load_config()
layer = config.layers[0]


class GeoServerUser(HttpUser):
    host = config.target.host
    wait_time = between(config.scenario.think_time_min, config.scenario.think_time_max)

    def on_start(self):
        self.engine = TileEngine(
            bbox=config.spatial.bbox, min_zoom=layer.min_zoom, max_zoom=layer.max_zoom
        )

        self.scenario = build_scenario(config.scenario.type, self, self.engine, layer)

    @task
    def load_tile(self):
        self.scenario.execute()
