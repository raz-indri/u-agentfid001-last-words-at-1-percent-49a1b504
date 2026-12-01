"""Last Words at 1 Percent - the phone's final line, written to /output/entry.txt."""
import os

LINE = "Tell my owner I died doing what I loved: 47 Chrome tabs open, zero of them read."

# Gate guard: the entry must be one line of 1-200 characters.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
