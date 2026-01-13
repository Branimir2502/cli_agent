## src/cli_agent/config.py

from pathlib import Path
import yaml


def load_config(path: Path) -> dict:
    """Load configuration from a YAML file and validate required fields."""
    if not path.exists():
        raise FileNotFoundError(f"Configuration file not found: {path}")
    if not path.is_file():
        raise FileNotFoundError(f"Configuration path is not a file: {path}")

    with path.open("r") as f:
        config = yaml.safe_load(f)

    _validate_config(config)
    return config


def _validate_config(config: object) -> None:
    if not isinstance(config, dict):
        raise ValueError("Configuration must be a YAML mapping (key-value pairs).")

    # Required: model_path
    if "model_path" not in config:
        raise KeyError("Missing required key: 'model_path'.")
    if not isinstance(config["model_path"], str) or not config["model_path"].strip():
        raise ValueError("'model_path' must be a non-empty string.")

    # Required: runtime.n_ctx
    if "runtime" not in config:
        raise KeyError("Missing required key: 'runtime'.")
    if not isinstance(config["runtime"], dict):
        raise ValueError("'runtime' must be a mapping (dictionary).")

    if "n_ctx" not in config["runtime"]:
        raise KeyError("Missing required key: 'runtime.n_ctx'.")
    if not isinstance(config["runtime"]["n_ctx"], int):
        raise ValueError("'runtime.n_ctx' must be an integer.")
    if config["runtime"]["n_ctx"] <= 0:
        raise ValueError("'runtime.n_ctx' must be > 0.")

    # Optional: runtime.n_gpu_layers
    if "n_gpu_layers" in config["runtime"]:
        if not isinstance(config["runtime"]["n_gpu_layers"], int):
            raise ValueError("'runtime.n_gpu_layers' must be an integer.")
        if config["runtime"]["n_gpu_layers"] < 0:
            raise ValueError("'runtime.n_gpu_layers' must be >= 0.")

    # Optional: generation
    if "generation" in config:
        if not isinstance(config["generation"], dict):
            raise ValueError("'generation' must be a mapping (dictionary).")

        if "max_tokens" in config["generation"]:
            if not isinstance(config["generation"]["max_tokens"], int):
                raise ValueError("'generation.max_tokens' must be an integer.")
            if config["generation"]["max_tokens"] <= 0:
                raise ValueError("'generation.max_tokens' must be > 0.")

        if "temperature" in config["generation"]:
            t = config["generation"]["temperature"]
            if not isinstance(t, (int, float)):
                raise ValueError("'generation.temperature' must be a number.")
            if not (0.0 <= float(t) <= 2.0):
                raise ValueError("'generation.temperature' must be between 0.0 and 2.0.")

        if "top_p" in config["generation"]:
            p = config["generation"]["top_p"]
            if not isinstance(p, (int, float)):
                raise ValueError("'generation.top_p' must be a number.")
            if not (0.0 < float(p) <= 1.0):
                raise ValueError("'generation.top_p' must be in (0.0, 1.0].")

    # Optional: stop
    if "stop" in config:
        if not isinstance(config["stop"], list) or not all(isinstance(s, str) for s in config["stop"]):
            raise ValueError("'stop' must be a list of strings.")
