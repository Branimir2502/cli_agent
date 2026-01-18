# scripts/run_benchmark.py

import argparse
import sys
from pathlib import Path

from cli_agent.benchmark import benchmark_generate
from cli_agent.config import load_config
from cli_agent.model import load_model

BENCH_PROMPT = "Explain a simple idea in one sentence."
BENCH_MAX_TOKENS = 64


def main() -> int:
    parser = argparse.ArgumentParser(description="Run benchmark for cli-agent")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config/default.yaml"),
        help="Path to the configuration file",
    )
    args = parser.parse_args()

    try:
        config = load_config(args.config)
        model = load_model(
            Path(config["model_path"]),
            config["runtime"]["n_ctx"],
            config["runtime"]["n_gpu_layers"],
        )
    except (KeyError, ValueError, FileNotFoundError, OSError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    result = benchmark_generate(model, BENCH_PROMPT, max_tokens=BENCH_MAX_TOKENS)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())