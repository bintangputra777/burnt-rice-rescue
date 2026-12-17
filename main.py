import os

TEXT = """1. Off heat now; don't stir. Spoon only the pale top rice into a clean bowl, stopping 2 cm above the scorched layer.
2. Lay a clean damp cloth over the bowl 5 minutes; it traps steam and pulls off the burnt smell.
3. Fluff with a fork, pick out any dark grains, serve."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
