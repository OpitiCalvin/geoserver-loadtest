from collections import defaultdict


class MetricsCollector:
    def __init__(self):
        self.cache_hits = 0
        self.cache_misses = 0
        self.errors = defaultdict(int)

    def inspect_headers(self, response):
        cache = response.headers.get("geowebcache-cache-result", "").upper()

        if cache == "HIT":
            self.cache_hits += 1
        elif cache == "MISS":
            self.cache_misses += 1

    def record_error(self, error):
        self.errors[error] += 1


collector = MetricsCollector()
