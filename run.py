import json
import sys
from pathlib import Path
import scanner
from matcher import scan_text

ROOT = Path(__file__).parent
watch = json.loads((ROOT / "watchlist.json").read_text())

if "--demo" in sys.argv:   # offline, fake data only
    text = (ROOT / "sample_data/fake_leak.txt").read_text()
    for f in scan_text(text, "sample_data/fake_leak.txt", watch, "demo"):
        print(f["severity"], f["kind"], f["detail"])
else:
    for name, status, message in scanner.scan(watch):
        print(f"{name}: {status}, {message}")
