"""Parameter and VRAM budget from the existing tensor catalogue."""

import json
from pathlib import Path

src = Path(r"E:\Github\ai-assistent-universal-coder\.aeos\evidence\deepseek-v41-structure.json")
data = json.loads(src.read_text(encoding="utf-8"))
bytes_per_param = {"BF16": 2, "F32": 4, "F8_E4M3": 1, "F8_E8M0": 1, "I8": 0.5}
print("dtype storage GiB | params if that dtype")
total_weight = 0
for dtype, nbytes in data["dtype_bytes"].items():
    params = nbytes / bytes_per_param[dtype]
    kind = "scale" if dtype == "F8_E8M0" else "packed-fp4" if dtype == "I8" else "weight"
    if dtype != "F8_E8M0":
        total_weight += params
    print(f"{dtype:8} {nbytes/1024**3:8.2f} GiB  {params/1e9:8.2f} B  {kind}")
print(f"weight_params_B {total_weight/1e9:.2f}")
print("--- layers GiB ---")
for key, row in data["layers"].items():
    print(f"{key:12} {row['bytes']/1024**3:7.3f}")
