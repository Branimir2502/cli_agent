# Design Overview

## Purpose

This repo is a small harness around `llama.cpp` for two jobs:

1. Run a local model with a known-good config.
2. Generate that config by benchmarking a limited parameter set (`n_ctx`, `n_gpu_layers`).

---

## Architecture

Two concerns, two entry points:

- **Benchmark / provisioning (offline):** `src/cli_agent/run_benchmark.py` (`benchmark`)
- **Runtime (online):** `src/cli_agent/main.py` (`cli-agent`)

---

## Benchmark Runner

`src/cli_agent/run_benchmark.py`

- Sweeps feasible `n_ctx` and `n_gpu_layers` under baseline constraints.
- Writes raw results to `benchmarks.json`.
- Emits best-known configs:
  - `config/best.cpu.yaml`
  - `config/best.nvidia.yaml` (only if GPU offload probe succeeds)

GPU availability is detected by attempting a minimal GPU-offloaded model load.

---

## Runtime

`src/cli_agent/main.py`

- Loads config (default + optional CPU/GPU profile).
- Loads the model, runs inference, exits cleanly.
- No benchmarking logic.

---

## Configuration

- `config/default.yaml`: model path, baseline runtime constraints, generation defaults (and optional benchmark settings).
- `config/best.*.yaml`: generated best-known runtime parameters per machine.

---

## Non-scope

No training, distributed execution, UI, or framework abstraction. This is a benchmark + config generator around `llama.cpp`.
