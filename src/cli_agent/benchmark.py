# src/cli_agent/benchmark.py

import time

def benchmark_generate(model, prompt: str, max_tokens: int) -> dict:

    # Time one generation
    t0 = time.perf_counter()

    result = model(
    prompt,
    max_tokens=max_tokens,
    temperature=0.0,
    top_p=1.0,
)
    
    t1 = time.perf_counter()

    # Extract generated text
    text = result["choices"][0]["text"]

    # Count tokens (generated only)
    n_tokens = len(model.tokenize(text.encode("utf-8")))

    # Compute metrics and return
    seconds = t1 - t0
    
    tokens_per_second = n_tokens / seconds if seconds > 0 else 0.0
    return {
        "n_tokens": n_tokens,
        "seconds": seconds,
        "tokens_per_second": tokens_per_second
    }
