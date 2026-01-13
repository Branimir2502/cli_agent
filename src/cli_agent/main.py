# src/cli_agent/main.py

from pathlib import Path
from cli_agent.config import load_config
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="CLI Agent")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config/default.yaml"),
        help="Path to the configuration file")

    args = parser.parse_args()

    try:
        config = load_config(args.config)
        print("Configuration loaded successfully:")
    except (KeyError, ValueError, FileNotFoundError) as e:
        print(f"Error loading configuration: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 