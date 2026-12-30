# Student Data Cleaning

A small project that cleans a **synthetic** student dataset (no real people) using Python and pandas.

## Files
| File | Description |
|---|---|
| `generate_data.py` | Creates the raw data |
| `clean_data.py` | Cleans the data |
| `data/students_raw.csv` | 100 rows with missing values and duplicates |
| `data/students_clean.csv` | 90 clean rows |
| `data/change_summary.csv` | Count of each type of change |
## Run
pip install -r requirements.txt
python generate_data.py
python clean_data.py
```

## Changes
| Change | Column | Count |
|---|---|---|
| Standardized text | name | 4 |
| Removed duplicate rows | all | 10 |
| Filled with median (21) | age | 6 |
| Filled with median (3.48) | gpa | 8 |
| Filled with median (76) | attendance_pct | 6 |
| Filled with "Unknown" | major | 5 |
| Filled with "Unknown" | city | 7 |

Rows: 100 → 90. Missing values after cleaning: 0.
