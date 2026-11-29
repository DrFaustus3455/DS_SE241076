# Before and after summary

- Rows before: 200
- Rows after: 200 (no rows deleted)
- Columns before: 10, after: 11
- Columns dropped: customer_ref (identical copy of customer_id), status (constant 'completed')
- Flag columns added: flag_malformed_row, flag_price_outlier, flag_possible_duplicate

| Column | Missing before | Missing after |
|---|---|---|
| order_id | 0 | 0 |
| customer_id | 0 | 0 |
| customer_ref | 0 | dropped |
| city | 0 | 0 |
| category | 0 | 0 |
| quantity | 2 | 3 |
| unit_price | 3 | 3 |
| order_date | 5 | 5 |
| status | 1 | dropped |
| notes | 156 | 156 |

Note: quantity goes 2 -> 3 because '2o' (text, not a missing-looking value) was set to missing after the numeric conversion.

Note: 'notes' is blank on purpose when an order has no note, so its missing count is not an error.

Flag counts: malformed rows = 2, price outliers = 0, possible duplicates = 0

Extra values cut off long rows: {'1121': ['unexpected']}
Raw file SHA-256 (unchanged): 290cb893a8e6556deb75dcf43a122e4b1051101eb6f5816cb55953b3f895c367