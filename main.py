# Honest Line - make.fun entry
# ==============================
# This Python script writes a single honest line to an output file.
# It uses only Python 3 standard library and respects the MAKEFUN_OUTPUT_DIR
# environment variable, falling back to "/output" if not set.
# The entry text is fixed and must remain identical across all completions.

import os

# Output directory: use custom env var or default to /output
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

# The one honest line entry (must stay identical everywhere)
entry_text = "'You are the world's leading expert.' Cool. The question is why the printer is offline. The answer, from everything humanity has ever written: unplug it and plug it back in."

# Create output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

# Write the entry to entry.txt
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry_text)