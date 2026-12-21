"""Make the two downloadable model files of the GitHub release train-llm-v1 (weights and config only).

    python export.py ../t13_preference_tuning/dpo.pt OUT_DIR
"""
import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).parent.parent / "tinyllm"))
from finetune import load  # noqa: E402

out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
m, cfg = load(sys.argv[1]); m.eval()
torch.save({"config": cfg, "state": m.state_dict()}, out / "tinystories-22m.pt")
q = torch.ao.quantization.quantize_dynamic(m, {torch.nn.Linear}, dtype=torch.qint8)
torch.save({"config": cfg, "int8": True, "state": q.state_dict()}, out / "tinystories-22m-int8.pt")
