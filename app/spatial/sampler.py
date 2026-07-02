import random


def random_point_in_bbox(bbox):
    x = random.uniform(bbox.minx, bbox.maxx)
    y = random.uniform(bbox.miny, bbox.maxy)

    return x, y

def choose_hotspot(hotspots):
    total = sum(h.weight for h in hotspots)
    pick = random.uniform(0, total)

    cumulative = 0
    for hotspot in hotspots:
        cumulative += hotspot.weight
        if cumulative >= pick:
            return hotspot

    return hotspots[-1]