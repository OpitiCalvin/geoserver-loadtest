from prometheus_client import Counter, Histogram

wmts_requests = Counter(
    "wmts_requests_total", "Total_WMTS requests", ["scenario", "status"]
)

cache_events = Counter("wmts_cache_total", "Cache hit/miss totals", ["result"])

latency = Histogram("wmts_request_latency_seconds", "WMTS request latency")
