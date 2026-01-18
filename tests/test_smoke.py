# tests/smoke_test.py

from pathlib import Path
from cli_agent.config import load_config

def test_load_default_config():
    config_path = Path("config/default.yaml")
    config = load_config(config_path)

    assert isinstance(config, dict)
    