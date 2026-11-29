# Questions for the shop owner

1. "Prices:" Can you give us the correct 'unit_price' for orders 1023, 1077 and 1140? Is there a price list we can check against?
2. "Quantity:" Order 1054 says '2o'. Was it 2 or 20? Orders 1031 and 1088 say 'N/A'; do you have the paper or system record?
3. "Dates:" Five orders (1012, 1040, 1099, 1150, 1171) have no date. Can the order system tell us?
4. "Cut-off rows:" Order 1040 stops after 'unit_price', and order 1121 has an extra value, 'unexpected'. Did the export break for these rows, and what should that value be?
5. "Status:" Every order says 'completed'. Does your system hide cancelled or returned orders, or are they genuinely missing? This matters because revenue would be overstated.
6. "customer_ref:" It is identical to 'customer_id' in every row. Is it supposed to be a different ID (e.g. loyalty number)?
7. "Cities:" Can we treat 'KHI' as Karachi everywhere? Do you ever ship to other cities?
8. "Reporting period:" The data stops on 29 June 2026. Is the file for next month's report complete, or is a newer export available?
9. "Currency / returns:" Is 'unit_price' in PKR before or after discounts, and does it include delivery?
