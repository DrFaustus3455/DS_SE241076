# Decision Log

|-- Entry 1
| |-- Problem: Blank order dates
| |-- Evidence: Orders 1012, 1099, 1150, and 1171 have blank 'order_date' values.
| |-- Decision: Keep the dates missing and flag these rows.
| |-- Reason: The file gives no basis to determine the dates. Guessing or using a nearby date could misrepresent when an order occurred.

|-- Entry 2
| |-- Problem: Unknown unit prices
| |-- Evidence: 'unit_price' is '?' for orders 1023 and 1140, and blank for order 1077.
| |-- Decision: Treat these entries as missing for analysis while retaining the original values for traceability.
| |-- Reason: Guessing a price or using an average would invent order values; retaining the raw entries preserves the evidence.

|-- Entry 3
| |-- Problem: Unknown quantities
| |-- Evidence: 'quantity' is 'N/A' for orders 1031 and 1088.
| |-- Decision: Treat these quantities as missing and flag the rows.
| |-- Reason: 'N/A' is not a numeric quantity. Replacing it with a typical quantity would invent data.

|-- Entry 4
| |-- Problem: Non-numeric quantity
| |-- Evidence: Order 1054 has '2o' in 'quantity'.
| |-- Decision: Flag the value and leave it missing for numeric calculations until it can be confirmed.
| |-- Reason: It might be a typo, but the file doesn’t show whether it means '20', '2', or something else. Automatically converting it could introduce an error.

|-- Entry 5
| |-- Problem: City values use different forms
| |-- Evidence: The 'city' field contains 'Karachi', 'karachi', and 'KHI'. For example, 'KHI' appears for orders 1010, 1020, and others.
| |-- Decision: Preserve the original value and flag the variants for confirmation before mapping 'KHI' to 'Karachi'.
| |-- Reason: Mapping an abbreviation assumes its meaning. Automatically standardizing it could change data incorrectly.

|-- Entry 6
| |-- Problem: Short row
| |-- Evidence: Order 1040 has 7 fields instead of the 10 fields in the header; 'order_date', 'status', and 'notes' are absent.
| |-- Decision: Keep the order, represent the absent fields as missing, and flag the row as structurally incomplete.
| |-- Reason: The first seven fields contain order information. Dropping the whole row would discard that data without a sufficient reason.

|-- Entry 7
| |-- Problem: Extra field
| |-- Evidence: Order 1121 has an extra value, 'unexpected', after an empty 'notes' field.
| |-- Decision: Keep the order, flag it, and preserve the extra value separately rather than assigning it to 'notes'.
| |-- Reason: Putting the extra value in 'notes' would silently change its meaning. Dropping the row would discard otherwise usable fields.

|-- Entry 8
| |-- Problem: Same information may appear in two columns
| |-- Evidence: For example, order 1001 has 'C027' in both 'customer_id' and 'customer_ref'.
| |-- Decision: Retain both columns and ask the owner whether they have different purposes.
| |-- Reason: Dropping one assumes the fields are interchangeable; matching values alone don’t establish that.

|-- Entry 9
| |-- Problem: Blank notes
| |-- Evidence: The 'notes' field is blank in many rows; for example, order 1001.
| |-- Decision: Preserve blank notes as missing/blank and ask whether notes are optional.
| |-- Reason: Filling blanks with 'none' would claim there was no note, which the file does not confirm.

|-- Entry 10
| |-- Problem: 'Status' never changes
| |-- Evidence: 'completed' in all 199 rows that have a value;
| |-- Decision: Drop 'status', ask the owner (see questions)
| |--Reason: Constant column cannot help any analysis, and the missing value in 1040 is only a side effect of truncation.

|-- Entry 11
| |-- Problem: No values below zero or impossible dates
| |-- Evidence: quantity 1, min price 100, dates 2026-03-01 to 2026-06-29
| |-- Decision: removal; tests enforce ranges
| |-- Reason: Nothing impossible exists, so no deletion is justified. Rejected: dropping the lowest/highest values just because they are extreme.
