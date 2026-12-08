import csv
import json
from pathlib import Path

root = Path(__file__).parent
states = json.loads((root / "states.json").read_text(encoding="utf-8"))
with (root / "tasks.csv").open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
if any(row["status"] not in states for row in rows):
    raise ValueError("Неизвестный статус задачи")
done = sum(row["status"] == "Готово" for row in rows)
print(f"Готово: {done} из {len(rows)}")
