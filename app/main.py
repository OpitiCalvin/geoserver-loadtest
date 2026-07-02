from app.core.config import load_config
from app.core.logger import get_logger
from app.wmts.discovery import discover
from app.wmts.validator import validate_layers
from app.spatial.tile_engine import TileEngine

logger = get_logger("bootstrap")


def bootstrap():
    config = load_config()
    logger.info("Configuration loaded")
    logger.info(f"Target: {config.target.host}")
    logger.info(f"Layers loaded: {len(config.layers)}")

    capabilities = discover(
        config.target.host, config.target.verify_ssl, config.target.timeout_seconds
    )
    logger.info(f"Discovered {len(capabilities.layers)} layers")

    for layer in capabilities.layers:
        logger.info(f"Layer: {layer.identifier}")

    validate_layers(config, capabilities)

    engine = TileEngine(bbox=config.spatial.bbox, min_zoom=8, max_zoom=16)

    for _ in range(10):
        tile = engine.random_tile()
        print(tile)


if __name__ == "__main__":
    bootstrap()
