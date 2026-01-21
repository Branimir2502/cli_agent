# `cli-agent` (v1.0.0)

A minimal, fully local **CLI-based text-to-text agent** built around a small language model (SLM).

This project is designed as a **learning-focused, portfolio-quality system** for junior and early-career applied AI engineers interested in **local inference, system structure, and performance awareness**.

---

## Scope (v1.0.0)

Version **v1.0.0** is intentionally limited and frozen.

It provides:

* Fully offline inference on a local machine
* A simple command-line interface
* Local model execution via `llama.cpp`
* File-based runtime configuration
* Basic performance benchmarking
* Clean, explainable Python project structure

Anything outside this list is explicitly **out of scope** for v1.0.0.

---

## Non-Goals

This project does **not** aim to:

* Maintain conversation state or long-term memory
* Implement routing, tools, or hybrid inference
* Provide a web or graphical interface
* Use cloud services or external APIs
* Serve as a general-purpose chatbot framework

These features are intentionally excluded to preserve clarity and correctness.

---

## Architecture Overview

High-level data flow:

CLI → Configuration → Model → Output
                ↘ Benchmarking 


Each component has a single responsibility and minimal coupling.

A plain-language explanation of the design and trade-offs is provided in `docs/design.md`.

---

## Technology Stack

* **Language:** Python
* **Inference backend:** `llama.cpp`
* **Model format:** GGUF
* **Interface:** Command-line (CLI)
* **Execution:** Fully local, offline
* **Primary target:** PC

---

## Repository Structure

* `src/cli_agent/` — core application code
* `config/` — runtime configuration files
* `scripts/` — helper scripts (e.g. benchmarks)
* `tests/` — minimal smoke and correctness tests
* `docs/` — design notes and architectural explanations

---

## Install

CPU (default):
python -m pip install -e .

CUDA (optional, NVIDIA GPUs only):
python -m pip install llama-cpp-python --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cu124
python -m pip install -e .

---

## Configuration

Runtime behavior is controlled via a YAML configuration file
(e.g. `config/default.yaml`).

Configuration is externalized to keep code deterministic and reproducible.

---

## Typical Workflow

1. Edit `config/default.yaml` to set model path and runtime constraints.

2. Run benchmarking to derive best-known runtime parameters:
* scripts/run_benchmark.py
This generates:
* config/best.cpu.yaml
* config/best.nvidia.yaml (only if GPU offload is available)

3. Run the agent:
Default (base config):
* cli-agent
* cli-agent --cpu
* cli-agent --gpu
* cli-agent --prompt "Summerize this:"
* cli-agent --config config/default.yaml --gpu --prompt "Explain attention.

---

## Benchmarking

Basic performance benchmarks are included in v1.0.0, focusing on inference latency,
throughput, and resource usage under different runtime configurations.

Results and usage examples will be documented once measurements are available.

---

## Development Notes

* Built incrementally with explicit version milestones
* Emphasis on correctness, clarity, and explainability
* Features are added only after previous versions are complete

---

## Roadmap (Planned)

* **v1.1:** memory-aware fast path
* **v1.2:** dual routing (fast heuristics vs SLM reasoning)
* **v1.3:** local document retrieval and degradation analysis

---

## License

No license specified yet. Intended for educational and portfolio use.

---