"""Generate a synthetic student dataset with deliberate data quality problems."""
import random
from pathlib import Path

import pandas as pd

random.seed(42)  # same "random" data on every run

FIRST = ["Sara", "Noura", "Reem", "Lama", "Huda", "Omar", "Khalid", "Faisal", "Ahmed", "Yousef"]
LAST = ["Alharbi", "Alqahtani", "Alotaibi", "Alshehri", "Aldosari", "Alzahrani", "Almutairi", "Alghamdi", "Alsubaie"]
MAJORS = ["Data Science", "Computer Science", "MIS", "Cybersecurity"]
CITIES = ["Riyadh", "Jeddah", "Dammam", "Abha"]

# 90 unique records (every name is used once)
names = [f"{f} {l}" for f in FIRST for l in LAST]
random.shuffle(names)
rows = []
for i, name in enumerate(names, start=1):
    rows.append({
        "student_id": f"S{i:03d}",
        "name": name,
        "age": str(random.randint(18, 25)),
        "major": random.choice(MAJORS),
        "city": random.choice(CITIES),
        "gpa": f"{random.uniform(2.0, 5.0):.2f}",
        "attendance_pct": str(random.randint(55, 100)),
    })

# Missing values, written in different ways as real data often is
for column, how_many in {"age": 6, "major": 5, "city": 7, "gpa": 8, "attendance_pct": 6}.items():
    for index in random.sample(range(len(rows)), how_many):
        rows[index][column] = random.choice(["", "N/A", "null"])

# 10 duplicates: 6 exact copies and 4 with different letter case / extra spaces
originals = random.sample(rows, 10)
duplicates = [dict(r) for r in originals[:6]]
for r in originals[6:]:
    duplicates.append({**r, "name": f"  {r['name'].upper()} "})

all_rows = rows + duplicates
random.shuffle(all_rows)

Path("data").mkdir(exist_ok=True)
pd.DataFrame(all_rows).to_csv("data/students_raw.csv", index=False)
print(f"Created data/students_raw.csv with {len(all_rows)} rows")
