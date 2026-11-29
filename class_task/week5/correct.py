import pandas as pd
import numpy as np
from pathlib import Path

df = pd.read_csv(Path(__file__).with_name('salaries.csv'))
s = df["monthly_salary_pkr"].dropna().to_numpy()

before = {
    "mean": np.mean(s),
    "median": np.median(s),
    "std": np.std(s),
}
print(before)

ids = df["employee_id"].dropna().astype(str).str.strip()
print(ids.sort_values().tolist())

valid_format = ids.str.fullmatch(r"E\d{3}")
numbers = ids[valid_format].str[1:].astype(int)
missing_numbers = sorted(set(range(numbers.min(), numbers.max() + 1)) - set(numbers))

#print("Missing IDs:", [f"E{n:03d}" for n in missing_numbers])

new_employee = {
    "employee_id":"E401",
    "department":"Sales",
    "level":"Mid",
    "years_experience":4,
    "city":"Islamabad",
    "monthly_salary_pkr":70000
}

df.loc[len(df)] = new_employee

s2 = df["monthly_salary_pkr"].dropna().to_numpy()

after = {
    "mean": np.mean(s2),
    "median": np.median(s2),
    "std": np.std(s2),
}
print(after)

for k in before:
    change = after[k] - before[k]
    pct = change / before[k] * 100
    print(f"{k}: {before[k]:,.0f} -> {after[k]:,.0f}  (change {change:,.0f}, {pct:.1f}%)")