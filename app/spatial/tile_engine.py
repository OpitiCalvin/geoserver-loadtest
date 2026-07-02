import random

from app.spatial.mercator import mercator_to_tile
from app.spatial.sampler import random_point_in_bbox, choose_hotspot
from app.spatial.models import TileCoordinate


class TileEngine:
    def __init__(self, bbox, min_zoom, max_zoom, hotspots=None, zoom_weights=None):
        self.bbox = bbox
        self.min_zoom = min_zoom
        self.max_zoom = max_zoom
        self.hotspots = hotspots or []
        self.zoom_weights = zoom_weights

    def choose_zoom(self):
        zooms = list(range(self.min_zoom, self.max_zoom + 1))

        if self.zoom_weights:
            return random.choices(zooms, weights=self.zoom_weights, k=1)[0]

        return random.choice(zooms)

    def random_tile(self):
        zoom = self.choose_zoom()

        if self.hotspots:
            hotspot = choose_hotspot(self.hotspots)
            x, y = random_point_in_bbox(hotspot.bbox)
        else:
            x, y = random_point_in_bbox(self.bbox)

        row, col = mercator_to_tile(x, y, zoom)

        return TileCoordinate(zoom=zoom, row=row, col=col)
