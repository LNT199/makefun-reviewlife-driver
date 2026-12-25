"""Print the 2026 life review line."""

from pathlib import Path

entry = "★★☆☆☆ — My one 2026 rule was 'no takeout after 9 p.m.'; by December, the delivery driver had my gate code, my usual order, and knew I tip better when I'm sad."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
