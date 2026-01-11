# src/cli_agent/config.py

from importlib.resources import path
from pathlib import Path
import yaml

def load_config(path: Path) -> dict:
    """Load configuration from a YAML file."""
    with path.open('r') as f:
        return yaml.safe_load(f)