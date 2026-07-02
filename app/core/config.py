from pathlib import Path
import yaml
from app.core.models import AppConfig

CONFIG_PATH = Path("config/config.yaml")

def load_config() -> AppConfig:
    with open(CONFIG_PATH, "r") as f:
        data = yaml.safe_load(f)

    return AppConfig(**data)