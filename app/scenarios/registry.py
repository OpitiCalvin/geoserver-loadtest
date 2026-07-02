from app.scenarios.cache_hit import CacheHitScenario
from app.scenarios.cache_miss import CacheMissScenario
from app.scenarios.viewport_navigation import ViewportScenario

SCENARIOS = {
    "cache_hit": CacheHitScenario,
    "cache_miss": CacheMissScenario,
    "viewport_navigation": ViewportScenario,
}


def build_scenario(name, *args):
    scenario = SCENARIOS.get(name)

    if scenario is None:
        raise ValueError(f"Unknown scenario: {name}")

    return scenario(*args)
