#!/usr/bin/env python3
"""Validate portfolio documentation locally without network or private data."""
from pathlib import Path
import csv
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

def relative_links():
    checked = 0
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for destination in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if destination.startswith("#"):
                continue
            assert not re.match(r"^[a-z][a-z0-9+.-]*:", destination, re.I), f"Unexpected external link in {path}"
            target = (path.parent / destination.split("#", 1)[0]).resolve()
            assert target.is_relative_to(ROOT) and target.exists(), (path, destination)
            checked += 1
    print(f"PASS: {checked} relative markdown links")

def luminance(value):
    channels = [int(value[i:i+2], 16)/255 for i in (1, 3, 5)]
    linear = [x/12.92 if x <= 0.04045 else ((x+0.055)/1.055)**2.4 for x in channels]
    return sum(a*b for a, b in zip(linear, (0.2126, 0.7152, 0.0722)))

def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + .05)/(low + .05)

def palette():
    colors = json.loads((ROOT/"design/tokens.json").read_text())["colors"]
    assert colors == {"deepBlue":"#1D4E9E", "darkNavy":"#122C5D","amberAccent":"#F4A42C"}
    svg = ET.parse(ROOT/"assets/palette.svg")
    ns = {"svg": "http://www.w3.org/2000/svg"}
    assert svg.find("svg:title", ns) is not None
    assert svg.find("svg:desc", ns) is not None
    for pair in [(colors["deepBlue"],"#FFFFFF"), (colors["darkNavy"],"#FFFFFF"),
                 (colors["amberAccent"],colors["darkNavy"])]:
        ratio = contrast(*pair)
        assert ratio >= 4.5
        print(f"PASS: example pairing {pair[0]} / {pair[1]} has contrast {ratio:.2f}:1")

def aggregate():
    with (ROOT/"research/task-results.csv").open() as file:
        rows = list(csv.DictReader(file))
    assert [row["task_id"] for row in rows] == [f"T{i}" for i in range(1,10)]
    assert all(int(r["participants"]) == 5 for r in rows)
    assert all(0 <= int(r["completed"]) <= int(r["participants"]) for r in rows)
    completed = sum(int(r["completed"]) for r in rows)
    attempted = sum(int(r["participants"]) for r in rows)
    assert (completed, attempted) == (36, 45)
    print(f"PASS: aggregate task completion {completed}/{attempted} ({completed/attempted:.0%})")

def screen_count():
    lines = (ROOT/"design/screen-inventory.md").read_text().splitlines()
    table_rows = [line for line in lines if line.startswith("|")][2:]
    assert len(table_rows) == 12
    print("PASS: 12 reported screens listed")

if __name__ == "__main__":
    relative_links()
    palette()
    aggregate()
    screen_count()
