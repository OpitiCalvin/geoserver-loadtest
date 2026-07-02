import time
from app.metrics.prom_metrics import wmts_requests, cache_events, latency


class MetricsObserver:
    def record(self, response, scenario_name):
        status = str(response.status_code)

        wmts_requests.labels(scenario=scenario_name, status=status).inc()

        cache = response.headers.get("geowebcache-cache-result", "").upper()
        if cache in ("HIT","MISS"):
            cache_events.labels(result=cache).inc()

    def timed_request(self,fn):
        start = time.perf_counter()
        response = fn()
        latency.observe(time.perf_counter() - start)
        return response

observer = MetricsObserver()


