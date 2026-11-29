## Distinct values and formats observed

'order_id': four-digit values from 1001 through 1200.

- 'customer_id', 'customer_ref': values use the format 'C' followed by three digits. The two columns appear to match in the records.
- 'city': 'Islamabad', 'Lahore', 'Karachi', 'karachi', 'KHI'.
- 'category': 'Home', 'Electronics', 'Grocery', 'Fashion'.
- 'quantity': numeric entries are whole numbers; unusual entries include 'N/A' and '2o'.
- 'unit_price': numeric entries are whole numbers; unusual entries include '?' and a blank value.
- 'order_date': dates use 'YYYY-MM-DD' when present; observed dates range from 2026-03-01 to 2026-06-29.
- 'status': 'completed' wherever present.
- 'notes': examples of nonblank values are 'fragile', 'call before delivery', and 'gift wrap'.

### Completeness — Is anything missing?

- Four 'order_date' values are blank; order 1040 also omits its 'order_date'.
- Order 1040 omits 'status'.
- Blank or omitted 'notes' fields are frequent; see the missing-values table.
- 'unit_price' is blank for order 1077.
- 'quantity' contains 'N/A' for orders 1031 and 1088. These are nonblank markers, so they are not included in the blank counts.

### Validity — Are values in an allowed format?

- Order 1054 has '2o' in 'quantity', which is not numeric.
- 'unit_price' contains '?' for orders 1023 and 1140.
- Order 1040 has fewer fields than the 10-column header.
- Order 1121 has an extra field, 'unexpected', after an empty 'notes' field.
- These entries cannot be corrected from the file alone without risking a guessed value or interpretation.

### Consistency — Is the same thing recorded in the same form?

- The 'city' value appears as 'Karachi', 'karachi', and 'KHI'. For example, 'KHI' appears for orders 1010, 1020, 1070, 1077, 1081, 1088, 1109, 1110, 1113, 1118, 1126, 1134, 1140, 1152, 1169, and 1196.
- 'customer_id' and 'customer_ref' appear to contain the same information; for example, both are 'C027' for order 1001. Their intended difference is not explained in the file.
- 'status' is 'completed' wherever present. This uniformity may be intentional; the file does not state whether other statuses should be included.

### Uniqueness — Is each order represented once?

- The 'order_id' values run from 1001 through 1200, with each ID appearing once.
- Repeated 'completed' values are repeated category values, not evidence of duplicate orders.
- No duplicate order IDs were observed.
