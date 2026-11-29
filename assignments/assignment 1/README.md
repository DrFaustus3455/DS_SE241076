# Assignment 1: Data Detective

## How to run

'''
pip install pandas
py clean_orders.py
py test_orders.py
'''
Run both commands from this assignment folder. The cleaner reads 'data/raw/orders.csv', writes 'data/processed/orders_clean.csv' and 'data/processed/issue_report.csv', and reports the raw file's SHA-256 hash.

## Files

- 'data/raw/orders.csv' - original, never edited
- 'profile.md' - baseline profile of the raw data
- 'clean_orders.py' - all cleaning in code
- 'data/processed/orders_clean.csv' - result
- 'data/processed/issue_report.csv' - recorded anomalies and decisions
- 'decision_log.md' - problem, evidence, decision, reason
- 'test_orders.py' - 12 asserts
- 'before_after_summary.md' - before/after numbers
- 'questions_for_owner.md' - open questions
