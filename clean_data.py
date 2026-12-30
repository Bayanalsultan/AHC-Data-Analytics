"""Clean data/students_raw.csv: handle missing values and remove duplicates."""
import pandas as pd

INPUT = "data/students_raw.csv"
OUTPUT = "data/students_clean.csv"
SUMMARY = "data/change_summary.csv"

MISSING_TOKENS = ["", "N/A", "null"]
NUMERIC = ["age", "gpa", "attendance_pct"]
CATEGORICAL = ["major", "city"]

changes = []  # (type_of_change, column, count)

# 1. Load everything as text, so nothing is converted behind our back
df = pd.read_csv(INPUT, dtype=str, keep_default_na=False)
rows_before = len(df)

# 2. Standardize names: trim spaces and unify letter case
clean_names = df["name"].str.strip().str.title()
changes.append(("standardized_text", "name", int((clean_names != df["name"]).sum())))
df["name"] = clean_names

# 3. Turn every form of "missing" into one real missing value
df = df.mask(df.isin(MISSING_TOKENS))

# 4. Remove duplicate rows (before filling, so copies don't affect the median)
df = df.drop_duplicates().reset_index(drop=True)
changes.append(("removed_duplicate_rows", "all", rows_before - len(df)))

# A student ID must appear only once; stop if two records disagree
if df["student_id"].duplicated().any():
    raise ValueError("Same student_id with different data: review manually")

# 5. Numbers: fill with the median
for column in NUMERIC:
    df[column] = pd.to_numeric(df[column])
    missing = int(df[column].isna().sum())
    value = df[column].median()
    if column != "gpa":
        value = round(value)  # age and attendance are whole numbers
    else:
        value = round(value, 2)
    df[column] = df[column].fillna(value)
    changes.append((f"filled_missing_with_median ({value})", column, missing))

df[["age", "attendance_pct"]] = df[["age", "attendance_pct"]].astype(int)

# 6. Categories: fill with "Unknown"
for column in CATEGORICAL:
    missing = int(df[column].isna().sum())
    df[column] = df[column].fillna("Unknown")
    changes.append(("filled_missing_with_Unknown", column, missing))

# 7. Save the results
df = df.sort_values("student_id")
df.to_csv(OUTPUT, index=False, float_format="%.2f")
summary = pd.DataFrame(changes, columns=["type_of_change", "column", "count"])
summary.to_csv(SUMMARY, index=False)

print(summary.to_string(index=False))
print(f"\nRows before: {rows_before} | Rows after: {len(df)}")
print(f"Missing values left: {int(df.isna().sum().sum())}")
