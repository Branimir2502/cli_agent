# scripts/run_benchmark.py

import json
import sys
import time
from pathlib import Path
from typing import Any

from cli_agent.benchmark import benchmark_generate
from cli_agent.config import load_config
from cli_agent.model import load_model

CONFIG_PATH = Path("config/default.yaml")
OUTPUT_PATH = Path("benchmarks.json")

BENCH_PROMPT = "Explain a simple idea."
BENCH_MAX_TOKENS = 64
REPEATS = 3

MAX_GPU_LAYERS = 33
N_CTX_TRAIN_MAX = 131072


def ctx_sweep(start: int = 512, max_value: int = N_CTX_TRAIN_MAX) -> list[int]:
    vals: list[int] = []
    v = start
    while v <= max_value:
        vals.append(v)
        v *= 2
    return vals


def gpu_layers_sweep(max_layers: int = MAX_GPU_LAYERS) -> list[int]:
    vals = [0, 2, 4, 8, 16, 32, max_layers]
    out: list[int] = []
    seen: set[int] = set()
    for x in vals:
        if 0 <= x <= max_layers and x not in seen:
            out.append(x)
            seen.add(x)
    return out


def load_json_array(path: Path) -> list[dict[str, Any]]:
    try:
        obj = json.loads(path.read_text())
        return obj if isinstance(obj, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def main() -> int:
    try:
        config = load_config(CONFIG_PATH)
    except (KeyError, ValueError, FileNotFoundError, OSError) as e:
        print(f"Error loading config: {e}", file=sys.stderr)
        return 1

    model_path = Path(config["model_path"])
    results = load_json_array(OUTPUT_PATH)

    ctx_values = ctx_sweep()
    layer_values = gpu_layers_sweep()

    for n_ctx in ctx_values:
        reached_ctx_ceiling = False

        for n_gpu_layers in layer_values:
            for repeat in range(1, REPEATS + 1):
                test_id = len(results) + 1

                t0 = time.perf_counter()
                try:
                    model = load_model(model_path, n_ctx=n_ctx, n_gpu_layers=n_gpu_layers)
                    load_seconds = time.perf_counter() - t0
                except (ValueError, OSError, MemoryError) as e:
                    err = str(e)
                    status = "failed"

                    results.append(
                        {
                            "test_id": test_id,
                            "repeat": repeat,
                            "model_path": str(model_path),
                            "prompt": BENCH_PROMPT,
                            "max_tokens": BENCH_MAX_TOKENS,
                            "n_ctx": n_ctx,
                            "n_gpu_layers": n_gpu_layers,
                            "status": status,
                            "error": err,
                        }
                    )
                    OUTPUT_PATH.write_text(json.dumps(results, indent=2))

                    if n_gpu_layers == MAX_GPU_LAYERS:
                        reached_ctx_ceiling = True

                    continue

                bench = benchmark_generate(model, BENCH_PROMPT, max_tokens=BENCH_MAX_TOKENS)

                results.append(
                    {
                        "test_id": test_id,
                        "repeat": repeat,
                        "model_path": str(model_path),
                        "prompt": BENCH_PROMPT,
                        "max_tokens": BENCH_MAX_TOKENS,
                        "n_ctx": n_ctx,
                        "n_gpu_layers": n_gpu_layers,
                        "load_seconds": load_seconds,
                        "status": "ok",
                        **bench,
                    }
                )
                OUTPUT_PATH.write_text(json.dumps(results, indent=2))

        if reached_ctx_ceiling:
            print(f"Stopping ctx sweep after OOM at n_ctx={n_ctx} with n_gpu_layers={MAX_GPU_LAYERS}")
            break

    print(f"Wrote {len(results)} records to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
