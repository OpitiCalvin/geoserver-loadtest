import random
from app.scenarios.base import ScenarioBase
from app.core.wmts_request import build_wmts_url

class ViewportScenario(ScenarioBase):
    def __init__(self, user, navigator, engine, layer):
        super().__init__(user)
        self.navigator = navigator
        self.engine = engine
        self.layer = layer

    def execute(self):
        action = random.choice(["pan","zoom_in","zoom_out"])

        if action == "pan":
            self.navigator.pan()
        elif action == "zoom_in":
            self.navigator.zoom_in()
        else:
            self.navigator.zoom_out()

        tile = self.engine.random_tile()
        url = build_wmts_url(self.layer, tile)

        self.user.client.get(url)