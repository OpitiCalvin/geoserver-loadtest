from pydantic import BaseModel
from typing import List, Optional


class TileMatrix(BaseModel):
    identifier: str
    scale_denominator: float
    top_left_corner: tuple[float, float]
    tile_width: int
    tile_height: int
    matrix_width: int
    matrix_height: int


class TileMatrixSet(BaseModel):
    identifier: str
    supported_crs: str
    matrices: List[TileMatrix]


class Layer(BaseModel):
    identifier: str
    title: str
    formats: List[str]
    styles: List[str]
    matrix_set_links: List[str]


class Capabilities(BaseModel):
    layers: List[Layer]
    matrix_sets: List[TileMatrixSet]
