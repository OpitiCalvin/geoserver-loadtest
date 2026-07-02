from pydantic import BaseModel, Field
from typing import List, Literal, Optional

class Bounds(BaseModel):
    minx: float
    miny: float
    maxx: float
    maxy: float

class SpatialConfig(BaseModel):
    bbox: Bounds

class LayerConfig(BaseModel):
    name: str
    matrix_set: str
    min_zoom: int
    max_zoom: int
    format: str = "image/png"
    bounds: Optional[Bounds] = None

class TargetConfig(BaseModel):
    host: str
    timeout_seconds: int = 30
    verify_ssl: bool = True

class ScenarioConfig(BaseModel):
    type: Literal[
        "cache_hit",
        "cache_miss",
        "viewport_navigation",
        "mixed"
    ]
    think_time_min: float = 0.1
    think_time_max: float = 1.0

class AppConfig(BaseModel):
    target: TargetConfig
    layers: List[LayerConfig]
    scenario: ScenarioConfig
    spatial: SpatialConfig

class RuntimeConfig(BaseModel):
    workers: int = 4
    log_level: str = "INFO"
    locust_port: int = 8089

runtime: RuntimeConfig = RuntimeConfig()