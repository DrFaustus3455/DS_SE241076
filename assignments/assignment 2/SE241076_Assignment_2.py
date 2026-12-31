import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display
from math import isclose

db = Path(__file__).resolve().with_name("shop.db")
conn = sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)

def run_sql(sql):
    return pd.read_sql_query(sql, conn)

# Q1
# I will join customers to orders using customer_id, 
# keep only delivered orders, group by customer ID with name and city,
# and rank customers by the sum of their order totals.


# sql1 = '''
# SELECT c.customer_id, c.name, c.city,
#        COUNT(o.order_id) AS orders,
#        ROUND(SUM(o.total_amount), 2) AS revenue
# FROM customers AS c
# JOIN orders AS o ON c.customer_id = o.customer_id
# WHERE o.status = 'delivered'
# GROUP BY c.customer_id, c.name, c.city
# ORDER BY revenue DESC, c.customer_id
# LIMIT 10;
# '''
# top = run_sql(sql1)
# display(top)
# r = top.iloc[0]
# print(f"Answer: {r['name']} from {r['city']} (ID {r['customer_id']}) ranks first with {r['orders']} delivered orders and revenue of {r['revenue']:,.2f}.")

#    customer_id             name       city  orders   revenue
# 0            7       Hamza Baig    Karachi      42  392261.5
# 1           49       Hamza Baig     Lahore      10  169886.5
# 2          267         Ali Raza    Karachi      13  166928.0
# 3          171       Hira Ahmed    Karachi      12  157912.5
# 4           55  Maryam Siddiqui    Karachi       9  141119.0
# 5          126       Bilal Khan    Karachi       9  138185.5
# 6           18   Shahid Qureshi    Karachi      12  129698.0
# 7           78      Hamza Ahmed    Karachi       8  128548.5
# 8          207      Saad Sheikh    Karachi       8  126350.5
# 9          103     Hira Hussain  Islamabad       9  122616.0

# Answer: Hamza Baig from Karachi (ID 7) ranks first with 42 delivered orders and revenue of 392,261.50.

# Q2 
# I will join delivered orders to their items and products, 
# calculate each item's revenue as quantity × unit price × (1 − discount), 
# treat missing discounts as zero, and sum the item revenue by product category.
sql2 = '''
SELECT p.category,
       ROUND(SUM(i.quantity * i.unit_price *
                 (1 - COALESCE(i.discount, 0))), 2) AS revenue
FROM orders AS o
JOIN order_items AS i ON o.order_id = i.order_id
JOIN products AS p ON i.product_id = p.product_id
WHERE o.status = 'delivered'
GROUP BY p.category
ORDER BY revenue DESC, p.category;
'''
categories = run_sql(sql2)
# display(categories)
# r = categories.iloc[0]
# print(f"Answer: {r['category']} generates the highest delivered category revenue of {r['revenue']:,.2f}.")

#       category    revenue
# 0      Grocery  5625515.5
# 1         Home  5114250.0
# 2      Fashion  3583310.0
# 3  Electronics  2725970.0
# 4   Stationery   829011.0
# Answer: Grocery generates the highest delivered category revenue of 5,625,515.50.

# Q3 — Monthly revenue and month-over-month growth
# I will group delivered orders by calendar month in SQL, 
# then use Pandas to calculate the percentage change compared with the preceding month; 
# the first month has no previous month within the dataset.

sql3 = '''
SELECT strftime('%Y-%m', order_date) AS month,
       COUNT(*) AS orders,
       ROUND(SUM(total_amount), 2) AS revenue
FROM orders
WHERE status = 'delivered'
GROUP BY month
ORDER BY month;
'''
monthly = run_sql(sql3)
# monthly['growth_pct'] = monthly['revenue'].pct_change() * 100
# display(monthly.round(2))
peak = monthly.loc[monthly['revenue'].idxmax()]
# growth_peak = monthly.loc[monthly['growth_pct'].idxmax()]
# print(f"Answer: Delivered revenue peaks in {peak['month']} at {peak['revenue']:,.2f}, while the strongest month-on-month growth is {growth_peak['growth_pct']:.2f}% in {growth_peak['month']}.")

#       month  orders    revenue  growth_pct
# 0   2025-10     131  1343095.5         NaN
# 1   2025-11     122  1211311.5       -9.81
# 2   2025-12     156  1679632.5       38.66
# 3   2026-01     171  1882195.0       12.06
# 4   2026-02     118  1276902.5      -32.16
# 5   2026-03     149  1635083.0       28.05
# 6   2026-04     138  1334056.0      -18.41
# 7   2026-05     142  1428328.5        7.07
# 8   2026-06     149  1544149.5        8.11
# 9   2026-07     153  1746357.0       13.10
# 10  2026-08     144  1648274.5       -5.62
# 11  2026-09     120  1148671.0      -30.31
# Answer: Delivered revenue peaks in 2026-01 at 1,882,195.00, 
# while the strongest month-on-month growth is 38.66% in 2025-12.

# Q4 — Payment methods and unpaid orders
# I will count distinct paid orders by payment method and divide 
# each count by the total number of distinct paid orders, then join unpaid payments to orders and check 
# their statuses to find any exception to the cancelled-or-pending rule. 
# Paid here means a non-null paid date, regardless of order status.

# sql4a = '''
# SELECT method, COUNT(DISTINCT order_id) AS paid_orders,
#        ROUND(100.0 * COUNT(DISTINCT order_id) /
#            (SELECT COUNT(DISTINCT order_id)
#             FROM payments WHERE paid_date IS NOT NULL), 2) AS share_pct
# FROM payments
# WHERE paid_date IS NOT NULL
# GROUP BY method
# ORDER BY paid_orders DESC, method;
# '''
# methods = run_sql(sql4a)
# display(methods)

# sql4b = '''
# SELECT o.status, COUNT(DISTINCT p.order_id) AS unpaid_orders
# FROM payments AS p
# LEFT JOIN orders AS o ON p.order_id = o.order_id
# WHERE p.paid_date IS NULL
# GROUP BY o.status
# ORDER BY unpaid_orders DESC;
# '''
# unpaid = run_sql(sql4b)
# display(unpaid)

# sql4c = '''
# SELECT COUNT(DISTINCT p.order_id) AS exceptions
# FROM payments AS p
# LEFT JOIN orders AS o ON p.order_id = o.order_id
# WHERE p.paid_date IS NULL
#   AND (o.status IS NULL OR o.status NOT IN ('cancelled', 'pending'));
# '''
# exceptions = int(run_sql(sql4c).iloc[0, 0])
# print('Unpaid exceptions:', exceptions)
# assert exceptions == 0
# shares = ', '.join(f"{row.method}: {row.share_pct:.2f}%" for row in methods.itertuples())
# print(f"Answer: The paid-order shares are {shares}, and all {unpaid['unpaid_orders'].sum()} unpaid orders are cancelled or pending (zero exceptions).")

#       method  paid_orders  share_pct
# 0       cash          729      40.32
# 1   jazzcash          367      20.30
# 2  easypaisa          363      20.08
# 3       card          349      19.30

#       status  unpaid_orders
# 0  cancelled            184
# 1    pending              8
# Unpaid exceptions: 0
# Answer: The paid-order shares are cash: 40.32%, jazzcash: 20.30%, easypaisa: 20.08%, card: 19.30%, and all 192 
# unpaid orders are cancelled or pending (zero exceptions).

# Q5
# I will sum delivered revenue for each city and segment using the customer ID join, 
# then pivot the SQL results in Pandas to compare cities and segments. 
# To measure revenue per customer, I will divide delivered revenue by all registered 
# customers in each segment, including those without delivered orders;
# I also show the delivered-customer-only rate for comparison.

# sql5a = '''
# SELECT c.city, c.segment,
#        ROUND(SUM(o.total_amount), 2) AS revenue
# FROM customers AS c
# JOIN orders AS o ON c.customer_id = o.customer_id
# WHERE o.status = 'delivered'
# GROUP BY c.city, c.segment
# ORDER BY revenue DESC;
# '''
# city_segment = run_sql(sql5a)
# pivot = city_segment.pivot_table(index='city', columns='segment',
#                                  values='revenue', aggfunc='sum', fill_value=0)
# display(pivot.round(2))

# sql5b = '''
# SELECT c.segment,
#        COUNT(DISTINCT c.customer_id) AS customers,
#        COUNT(DISTINCT o.customer_id) AS delivered_customers,
#        ROUND(COALESCE(SUM(o.total_amount), 0), 2) AS revenue
# FROM customers AS c
# LEFT JOIN orders AS o ON c.customer_id = o.customer_id
#      AND o.status = 'delivered'
# GROUP BY c.segment;
# '''
# segments = run_sql(sql5b)
# segments['revenue_per_customer'] = segments['revenue'] / segments['customers']
# segments['revenue_per_delivered_customer'] = segments['revenue'] / segments['delivered_customers']
# segments = segments.sort_values('revenue_per_customer', ascending=False)
# display(segments.round(2))
# best_pair = city_segment.iloc[0]
# best_segment = segments.iloc[0]
# print(f"Answer: {best_pair['city']}–{best_pair['segment']} leads with {best_pair['revenue']:,.2f}, and {best_segment['segment']} earns the most per registered customer ({best_segment['revenue_per_customer']:,.2f}).")

# segment      Premium    Regular
# city                           
# Islamabad   982820.0  2312627.0
# Karachi    1873883.0  5870938.0
# Lahore     1401730.5  3738903.5
# Peshawar    264399.0  1432755.5

#    segment  customers  delivered_customers     revenue  revenue_per_customer  revenue_per_delivered_customer
# 0  Premium         71                   70   4522832.5              63701.87                        64611.89
# 1  Regular        229                  229  13355224.0              58319.76                        58319.76
# Answer: Karachi–Regular leads with 5,870,938.00, and Premium earns the most per registered customer (63,701.87).

# sql6a = '''
# SELECT ROUND(SUM(total_amount), 2) AS revenue
# FROM orders
# WHERE status = 'delivered';
# '''
# sql6b = '''
# SELECT ROUND(SUM(i.quantity * i.unit_price *
#                  (1 - COALESCE(i.discount, 0))), 2) AS revenue
# FROM orders AS o
# JOIN order_items AS i ON o.order_id = i.order_id
# WHERE o.status = 'delivered';
# '''
# sql6c = '''
# SELECT ROUND(SUM(o.total_amount), 2) AS revenue
# FROM orders AS o
# JOIN order_items AS i ON o.order_id = i.order_id
# WHERE o.status = 'delivered';
# '''
# a = float(run_sql(sql6a).iloc[0, 0])
# b = float(run_sql(sql6b).iloc[0, 0])
# c = float(run_sql(sql6c).iloc[0, 0])
# display(pd.DataFrame({'calculation': ['(a) Orders', '(b) Items', '(c) Joined order totals (wrong)'],
#                       'revenue': [a, b, c]}))
# print(f"Inflation: {c-a:,.2f}; factor: {c/a:.2f}x")

# # Show the row grain before and after the join.
# grain = run_sql('''
# SELECT COUNT(DISTINCT o.order_id) AS delivered_orders,
#        COUNT(*) AS joined_item_rows
# FROM orders AS o
# JOIN order_items AS i ON o.order_id = i.order_id
# WHERE o.status = 'delivered';
# ''')
# display(grain)
# print(f"Answer: (a) and (b) agree at {a:,.2f}, but (c) is inflated to {c:,.2f} because an order total is repeated for every matching item row.")

#                        calculation     revenue
# 0                       (a) Orders  17878056.5
# 1                        (b) Items  17878056.5
# 2  (c) Joined order totals (wrong)  53634387.5

# Inflation: 35,756,331.00; factor: 3.00x

#    delivered_orders  joined_item_rows
# 0              1693              4246

# Answer: (a) and (b) agree at 17,878,056.50, but (c) is inflated to 53,634,387.50 because an order total is repeated for every matching item row.

#for fig_1
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(monthly['month'], monthly['revenue'], marker='o', color='#176b87', linewidth=2)
ax.scatter(peak['month'], peak['revenue'], color='#bc503c', zorder=3)
ax.set_title(f"Delivered revenue peaks in {peak['month']}")
ax.set_xlabel('Order month')
ax.set_ylabel('Delivered revenue (price units)')
ax.tick_params(axis='x', rotation=45)
ax.ticklabel_format(style='plain', axis='y')
ax.grid(axis='y', alpha=0.25)
fig.tight_layout()
plt.show()

#fir fig_2
sorted_cat = categories.sort_values('revenue', ascending=True)
fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(sorted_cat['category'], sorted_cat['revenue'],
        color=['#176b87' if x == categories.iloc[0]['category'] else '#91b7bf'
               for x in sorted_cat['category']])
ax.set_title(f"{categories.iloc[0]['category']} leads category revenue")
ax.set_xlabel('Delivered revenue (price units)')
ax.set_ylabel('Product category')
ax.set_xlim(left=0)
ax.ticklabel_format(style='plain', axis='x')
ax.grid(axis='x', alpha=0.2)
ax.set_axisbelow(True)
fig.tight_layout()
plt.show()