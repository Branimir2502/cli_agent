#  src/cli_agent/model.py

from pathlib import Path
import llama_cpp

def load_model(model_path: Path) -> llama_cpp.Llama:
    return llama_cpp.Llama(model_path=str(model_path))
