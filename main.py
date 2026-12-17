import os
line = "2030: my fridge orders the oat milk, my car apologizes for traffic, and I still say 'you too' when the waiter says enjoy your meal."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
