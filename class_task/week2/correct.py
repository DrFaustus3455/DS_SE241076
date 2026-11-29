from collections import Counter
from pathlib import Path
import pandas as pd

df = pd.read_csv(Path(__file__).with_name('orders.csv'))
rows = df.to_dict('records')

before_counts = Counter(row['city'] for row in rows)
print(before_counts)

corrected_cities = []
for row in rows:
  corrected_city = row['city'].strip().lower()

  if(corrected_city == 'khi'):
    corrected_city = 'karachi'

  corrected_cities.append(corrected_city)

after_counts = Counter(corrected_cities)
print(after_counts)

same_city_groups = {}

for row in rows:
    raw_city = row['city']
    normalized_city = raw_city.strip().lower()

    if normalized_city == 'khi':
        normalized_city = 'karachi'

    same_city_groups.setdefault(normalized_city, set()).add(raw_city.strip())

print("Same city spellings:")
for city, spellings in same_city_groups.items():
    if len(spellings) > 1:
        print(f"{city}: {sorted(spellings)}")