# src/cli_agent/main.py

from pathlib import Path
import argparse
import sys
import yaml

from cli_agent.config import load_config
from cli_agent.model import load_model

BEST_CPU_PATH = Path("config/best.cpu.yaml")
BEST_NVIDIA_PATH = Path("config/best.nvidia.yaml")


def _load_runtime_overrides(path: Path) -> dict:
    """
    Load only runtime overrides (n_ctx, n_gpu_layers) from a YAML config.
    Returns {} if file does not exist or does not contain expected keys.
    """
    if not path.exists():
        return {}

    raw = yaml.safe_load(path.read_text())
    if not isinstance(raw, dict):
        return {}

    runtime = raw.get("runtime")
    if not isinstance(runtime, dict):
        return {}

    overrides = {}
    if "n_ctx" in runtime:
        overrides["n_ctx"] = int(runtime["n_ctx"])
    if "n_gpu_layers" in runtime:
        overrides["n_gpu_layers"] = int(runtime["n_gpu_layers"])

    return overrides


def main() -> int:
    parser = argparse.ArgumentParser(description="CLI Agent")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config/default.yaml"),
        help="Path to the configuration file",
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--cpu",
        action="store_true",
        help="Use best CPU runtime parameters (overrides n_ctx/n_gpu_layers).",
    )
    group.add_argument(
        "--gpu",
        action="store_true",
        help="Use best NVIDIA runtime parameters (overrides n_ctx/n_gpu_layers).",
    )
    parser.add_argument(
        "--prompt",
        type=str,
        default="Explain a simple idea.",
        help="Prompt to send to the model",
    )

    args = parser.parse_args()

    
    try:
        config = load_config(args.config)
        runtime = config["runtime"]

        if args.cpu:
            overrides = _load_runtime_overrides(BEST_CPU_PATH)
            runtime["n_gpu_layers"] = int(overrides.get("n_gpu_layers", 0))
            if "n_ctx" in overrides:
                runtime["n_ctx"] = int(overrides["n_ctx"])

        elif args.gpu:
            overrides = _load_runtime_overrides(BEST_NVIDIA_PATH)
            if "n_ctx" in overrides:
                runtime["n_ctx"] = int(overrides["n_ctx"])
            if "n_gpu_layers" in overrides:
                runtime["n_gpu_layers"] = int(overrides["n_gpu_layers"])

        n_ctx = int(runtime["n_ctx"])
        n_gpu_layers = int(runtime.get("n_gpu_layers", 0))

        model = load_model(
            Path(config["model_path"]),
            n_ctx,
            n_gpu_layers,
        )

    except (KeyError, ValueError, FileNotFoundError, OSError) as e:
        print(f"Error loading configuration: {e}", file=sys.stderr)
        return 1

    gen = config.get("generation", {})
    try:
        result = model.create_chat_completion(
            messages=[{"role": "user", "content": args.prompt}],
            max_tokens=int(gen.get("max_tokens", 128)),
            temperature=float(gen.get("temperature", 0.0)),
            top_p=float(gen.get("top_p", 1.0)),
            stop=config.get("stop"),
        )
    finally:
        # Ensure resources are released promptly (useful for GPU runs)
        del model

    text = result["choices"][0]["message"]["content"].strip()
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
