import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
text = "'You are the world's leading expert.' Cool. The question is why the printer is offline. The answer, from everything humanity has ever written: unplug it and plug it back in."

os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
