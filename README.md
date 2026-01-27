# `cli-agent` (v1.0.0)

- A small CLI wrapper around `llama.cpp` for running local GGUF models and deriving machine-specific runtime settings.

- v1.0.0 is local inference plus a benchmark-driven configuration pass.

---

## Scope (v1.0.0)

It provides:

- Offline text generation (CPU, optional NVIDIA GPU offload)
- CLI entry point
- YAML-based runtime configuration
- Benchmark script to search a limited parameter space and write best configs

---

## Out of Scope (v1.0.0)

Not included in this version:

- Conversation state / long-term memory
- Tool use, routing, or multi-step agent logic
- Web/GUI interfaces
- Cloud services or external APIs
- A general-purpose chatbot framework

---

## Architecture Overview

High-level flow:

CLI -> config -> model -> output
    -> benchmark

---

## Repository Layout

- `src/cli_agent/` — package code and CLI entry point
- `config/` — configuration files (`default.yaml`, generated best configs)
- `tests/` — smoke/correctness tests
- `docs/` — design notes

---

## Install

Editable install:
- python -m pip install -e .

CUDA (optional, NVIDIA only). Install llama-cpp-python CUDA wheel, then install this repo:

- python -m pip install llama-cpp-python --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cu124

- python -m pip install -e .

---

## Typical Workflow

1. Edit `config/default.yaml` to set model path and runtime constraints.

2. Run benchmarking:
- benchmark

Outputs:
- config/best.cpu.yaml

- config/best.nvidia.yaml (only if GPU offload is available)

Run:
- cli-agent

Examples:
- cli-agent --cpu

- cli-agent --gpu

- cli-agent --prompt "Write a 6-sentence self-introduction as a command-line assistant."

- cli-agent --config config/default.yaml --gpu --prompt "Write a 6-sentence self-introduction as a command-line assistant."

---

## Benchmarking

- Basic performance benchmarks are included in v1.0.0, focusing on inference latency, throughput, and resource usage under different runtime configurations.

- Results and usage examples will be documented once measurements are available.

---

## Version Notes

- Future versions expand beyond v1.0.0 scope (memory, routing, retrieval). v1.0.0 remains a stable baseline.

---

## License

- Not set yet.

---