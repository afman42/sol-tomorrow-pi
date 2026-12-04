import os

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

line = (
    "SOL targets $69 by Friday: the $70.9 rejection is liquidated into Friday supply, "
    "draining the $65-67 range to $69; $64.5-65.5 support holds confirms the bounce, "
    "a $68.5 break invalidates it."
)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
