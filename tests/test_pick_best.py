# tests/test_pick_best.py

from cli_agent.run_benchmark import pick_best


def test_pick_best_prefers_largest_ctx_that_meets_min_tps():
    baseline_n_ctx = 1024

    results = [
        {"profile": "cpu", "status": "ok", "n_ctx": 1024, "n_gpu_layers": 0, "tokens_per_second": 20.0},
        {"profile": "cpu", "status": "ok", "n_ctx": 2048, "n_gpu_layers": 0, "tokens_per_second": 16.0},
        {"profile": "cpu", "status": "ok", "n_ctx": 4096, "n_gpu_layers": 0, "tokens_per_second": 14.0},
    ]

    best = pick_best(results, "cpu", baseline_n_ctx)

    assert best is not None
    assert best["n_ctx"] == 2048
    assert best["n_gpu_layers"] == 0