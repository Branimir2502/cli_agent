# scripts/run_benchmark.py

from pathlib import Path
from cli_agent.model import load_model
from cli_agent.benchmark import benchmark_generate

model = load_model(
    Path("models/Phi-4-mini-instruct-Q4_K_M.gguf"),
    n_ctx=2048,
    n_gpu_layers=32,
)

result = benchmark_generate(
    model,
    "Explain a simple idea.",
    max_tokens=64,
)

print(result)
