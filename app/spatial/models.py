from pydantic import BaseModel
from typing import Optional

class BoundingBox(BaseModel):
    minx: float
    miny: float
    maxx: float
    maxy: float

class Hotspot(BaseModel):
    name: str
    bbox: BoundingBox
    weight: float = 1.0

class TileCoordinate(BaseModel):
    zoom: int
    row: int
    col: int

class ViewPort(BaseModel):
    center_x: float
    center_y: float
    zoom: int