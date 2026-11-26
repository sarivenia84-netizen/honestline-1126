import os

output_dir = "/output"
entry_file = os.path.join(output_dir, "entry.txt")

os.makedirs(output_dir, exist_ok=True)

with open(entry_file, "w", encoding="utf-8") as f:
    f.write("You are the world's leading expert.")