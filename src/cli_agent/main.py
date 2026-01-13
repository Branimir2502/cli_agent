# src/cli_agent/main.py

from pathlib import Path
from cli_agent.config import load_config
import argparse

def main():
    parser = argparse.ArgumentParser(description="CLI Agent")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config/default.yaml"),
        help="Path to the configuration file")

    args = parser.parse_args()
    config = load_config(args.config)
    print("Configuration loaded successfully:")

if __name__ == "__main__":
    main() 