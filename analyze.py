"""Reproduce descriptive findings from the recorded lists (not another live test)."""
from csv import DictReader
from pathlib import Path
from collections import defaultdict

root = Path(__file__).parent
with (root / "data/recommendations.csv").open(encoding="utf-8", newline="") as f:
    rows = list(DictReader(f))
with (root / "data/scanner_results.csv").open(encoding="utf-8", newline="") as f:
    scans = list(DictReader(f))

lists = defaultdict(set)
for row in rows:
    lists[row["assistant"]].add(row["hotel_id"])
assert len(rows) == 15 and len(lists) == 3
assert all(len(items) == 5 for items in lists.values())
all_hotels = set.union(*lists.values())
common = set.intersection(*lists.values())
cg = lists["ChatGPT"] & lists["Gemini"]
union = lists["ChatGPT"] | lists["Gemini"]
print(f"Distinct hotels: {len(all_hotels)}")
print(f"Appeared in all three final lists: {', '.join(sorted(common))}")
print(f"ChatGPT/Gemini shared: {len(cg)}/5 each; Jaccard: {len(cg)/len(union):.0%}")
for scan in scans:
    appearances = sum(scan["hotel_id"] in items for items in lists.values())
    print(f'{scan["provider"]}: discoverability {scan["discoverability_pct"]}%, '
          f'final-list appearances {appearances}/{len(lists)}')
print("Note: final-list appearance is not proof of actual discovery, "
      "and reported prices are not independently verified.")
