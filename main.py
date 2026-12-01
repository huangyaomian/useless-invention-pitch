import os

TEXT = "Meet the Umbrella 2.0: a self-folding umbrella that folds itself away the second it starts raining, so you stay dry by never leaving the house — the first umbrella that solves rain by cancelling you."
assert 1 <= len(TEXT) <= 200, len(TEXT)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
