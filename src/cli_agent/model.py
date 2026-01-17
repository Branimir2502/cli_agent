#  src/cli_agent/model.py

from pathlib import Path
import llama_cpp

def load_model(model_path: Path, n_ctx: int, n_gpu_layers: int) -> llama_cpp.Llama:
    return llama_cpp.Llama(model_path=str(model_path), n_ctx=n_ctx, n_gpu_layers=n_gpu_layers)