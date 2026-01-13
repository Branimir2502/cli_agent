# src/cli_agent/main.py

from pathlib import Path
from cli_agent.config import load_config

def main():
    config_path = Path("config/default.yaml")
    config = load_config(config_path)

    print("Configuration loaded successfully:")
    for key, value in config.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main() 