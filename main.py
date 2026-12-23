import os

LINE = (
    "Sorry I'm late — the elevator stopped on all nine floors, "
    "collecting neighbors like it was assembling a heist crew."
)

assert 1 <= len(LINE) <= 160
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
