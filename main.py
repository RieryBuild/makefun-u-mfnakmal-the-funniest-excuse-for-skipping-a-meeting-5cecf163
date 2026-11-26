import os

LINE = "Can't join \u2014 I skipped this last Tuesday, nobody noticed, and Sarah's minutes credit me with nodding wisely. Twice."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
