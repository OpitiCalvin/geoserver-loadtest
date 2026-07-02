import math
WEB_MERCATOR_LIMIT = 20037508.342789244
WORLD_WIDTH = WEB_MERCATOR_LIMIT * 2
DEFAULT_TILE_SIZE = 256

def resolution(zoom: int, tile_size=DEFAULT_TILE_SIZE):
    initial_resolution = WORLD_WIDTH / tile_size
    return initial_resolution / (2**zoom)

def mercator_to_tile(x, y, zoom):
    res = resolution(zoom)

    col = int((x + WEB_MERCATOR_LIMIT) / (res * DEFAULT_TILE_SIZE))
    row = int((WEB_MERCATOR_LIMIT - y) / (res * DEFAULT_TILE_SIZE))

    return row, col

def tile_bounds(row, col, zoom):
    res = resolution(zoom)

    minx = col * DEFAULT_TILE_SIZE * res - WEB_MERCATOR_LIMIT
    maxx = (col + 1) * DEFAULT_TILE_SIZE * res - WEB_MERCATOR_LIMIT

    maxy = WEB_MERCATOR_LIMIT - row * DEFAULT_TILE_SIZE * res
    miny = WEB_MERCATOR_LIMIT - (row + 1) * DEFAULT_TILE_SIZE * res

    return minx, miny, maxx, maxy