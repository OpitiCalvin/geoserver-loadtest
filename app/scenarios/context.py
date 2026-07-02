from dataclasses import dataclass

@dataclass
class ScenarioContext:
    user: object
    layer: object
    engine: object = None
    navigator: object = None
    cached_tiles: list = None
    metrics: object = None
