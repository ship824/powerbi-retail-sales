"""Generate the sample retail dataset used by the Power BI model.

Writes five CSV files (one fact table, four dimensions) into ../data.
Deterministic: a fixed seed means the same numbers every run, so the
figures in the README and in any screenshots stay true.

Usage:  python scripts/generate_data.py
"""

import csv
import os
import random
from datetime import date, timedelta

SEED = 42
START = date(2024, 1, 1)
END = date(2026, 11, 30)
ORDERS = 24000

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, os.pardir, "data")

random.seed(SEED)


def write(name, header, rows):
    path = os.path.join(DATA, name)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(header)
        writer.writerows(rows)
    print(f"{name:<20} {len(rows):>7,} rows")


# ---------------------------------------------------------------- dim_date
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
        "Saturday", "Sunday"]

date_rows = []
day = START
while day <= END:
    quarter = (day.month - 1) // 3 + 1
    date_rows.append([
        int(day.strftime("%Y%m%d")),
        day.isoformat(),
        day.year,
        f"Q{quarter}",
        f"{day.year}-Q{quarter}",
        day.month,
        MONTHS[day.month - 1],
        MONTHS[day.month - 1][:3],
        day.strftime("%Y-%m"),
        day.day,
        day.isoweekday(),
        DAYS[day.weekday()],
        "Yes" if day.weekday() >= 5 else "No",
    ])
    day += timedelta(days=1)

write("dim_date.csv",
      ["DateKey", "Date", "Year", "Quarter", "YearQuarter", "MonthNumber",
       "MonthName", "MonthShort", "YearMonth", "DayOfMonth", "DayOfWeek",
       "WeekdayName", "IsWeekend"],
      date_rows)

# ------------------------------------------------------------- dim_product
CATALOGUE = [
    # category, subcategory, product, brand, cost, price
    ("Electronics", "Laptops", "UltraBook 13 Pro", "Nordex", 740, 1299),
    ("Electronics", "Laptops", "WorkMate 15", "Nordex", 520, 899),
    ("Electronics", "Laptops", "GameForce 17", "Vantyr", 980, 1699),
    ("Electronics", "Phones", "Lumen X5", "Kestrel", 310, 649),
    ("Electronics", "Phones", "Lumen X5 Mini", "Kestrel", 240, 499),
    ("Electronics", "Phones", "Astra Note 9", "Vantyr", 420, 849),
    ("Electronics", "Audio", "Echo Buds Air", "Sonari", 38, 99),
    ("Electronics", "Audio", "Studio Over-Ear 2", "Sonari", 86, 199),
    ("Electronics", "Audio", "Beam Soundbar 300", "Sonari", 120, 259),
    ("Home Office", "Monitors", "ClearView 27 QHD", "Nordex", 148, 299),
    ("Home Office", "Monitors", "ClearView 34 UW", "Nordex", 310, 629),
    ("Home Office", "Desks", "Rise Standing Desk", "Oakline", 196, 449),
    ("Home Office", "Desks", "Compact Writing Desk", "Oakline", 74, 169),
    ("Home Office", "Chairs", "ErgoFlex Task Chair", "Oakline", 128, 289),
    ("Home Office", "Chairs", "Mesh Back Pro", "Oakline", 92, 219),
    ("Accessories", "Input", "Silent Wireless Mouse", "Kestrel", 11, 29),
    ("Accessories", "Input", "Mechanical Keyboard K8", "Kestrel", 44, 109),
    ("Accessories", "Storage", "Portable SSD 1TB", "Vantyr", 58, 129),
    ("Accessories", "Storage", "Portable SSD 2TB", "Vantyr", 96, 209),
    ("Accessories", "Power", "65W GaN Charger", "Kestrel", 17, 45),
    ("Accessories", "Power", "Power Bank 20000", "Kestrel", 23, 59),
    ("Accessories", "Cables", "USB-C Hub 7-in-1", "Vantyr", 21, 55),
    ("Peripherals", "Printing", "LaserJet Home 200", "Printa", 112, 239),
    ("Peripherals", "Printing", "AllInOne Ink 450", "Printa", 68, 149),
    ("Peripherals", "Video", "StreamCam 1080", "Sonari", 34, 89),
    ("Peripherals", "Video", "StreamCam 4K", "Sonari", 79, 179),
    ("Peripherals", "Networking", "MeshRouter Duo", "Netvia", 88, 189),
    ("Peripherals", "Networking", "WiFi 6 Extender", "Netvia", 29, 69),
    ("Furniture", "Storage", "Filing Cabinet 3D", "Oakline", 83, 179),
    ("Furniture", "Lighting", "Arc Desk Lamp", "Oakline", 19, 49),
]

product_rows = []
for i, (cat, sub, name, brand, cost, price) in enumerate(CATALOGUE, start=1):
    product_rows.append([1000 + i, f"P{1000 + i}", name, cat, sub, brand,
                         round(cost, 2), round(price, 2)])

write("dim_product.csv",
      ["ProductKey", "ProductCode", "ProductName", "Category", "Subcategory",
       "Brand", "UnitCost", "UnitPrice"],
      product_rows)

# ------------------------------------------------------------ dim_customer
FIRST = ["Aisha", "Liam", "Priya", "Noah", "Mei", "Lucas", "Fatima", "Elena",
         "Omar", "Sofia", "Hugo", "Nadia", "Ethan", "Yara", "Diego", "Anika",
         "Tomas", "Leila", "Marcus", "Chen", "Ravi", "Ingrid", "Pablo",
         "Amara", "Jonas", "Keiko", "Samuel", "Zoe", "Idris", "Clara"]
LAST = ["Rahman", "Carter", "Patel", "Novak", "Lin", "Moreau", "Haddad",
        "Rossi", "Khan", "Santos", "Dubois", "Petrov", "Okafor", "Nilsen",
        "Garcia", "Mehta", "Kovac", "Fernandes", "Walsh", "Yamada",
        "Bergmann", "Costa", "Adeyemi", "Larsen", "Silva", "Hassan"]
SEGMENTS = [("Consumer", 0.55), ("Small Business", 0.28), ("Enterprise", 0.17)]
GEO = [
    ("London", "United Kingdom", "EMEA"),
    ("Manchester", "United Kingdom", "EMEA"),
    ("Paris", "France", "EMEA"),
    ("Berlin", "Germany", "EMEA"),
    ("Madrid", "Spain", "EMEA"),
    ("Dubai", "United Arab Emirates", "EMEA"),
    ("Port Louis", "Mauritius", "EMEA"),
    ("New York", "United States", "Americas"),
    ("Chicago", "United States", "Americas"),
    ("Austin", "United States", "Americas"),
    ("Toronto", "Canada", "Americas"),
    ("Sao Paulo", "Brazil", "Americas"),
    ("Singapore", "Singapore", "APAC"),
    ("Tokyo", "Japan", "APAC"),
    ("Sydney", "Australia", "APAC"),
    ("Mumbai", "India", "APAC"),
]


def weighted(options):
    r = random.random()
    cum = 0.0
    for value, weight in options:
        cum += weight
        if r <= cum:
            return value
    return options[-1][0]


# Every first/last pairing is unique, so the customer list has no duplicates.
pairings = [f"{f} {l}" for f in FIRST for l in LAST]
random.shuffle(pairings)

customer_rows = []
for i in range(1, 601):
    name = pairings[i - 1]
    city, country, region = random.choice(GEO)
    signup = START - timedelta(days=random.randint(0, 900))
    customer_rows.append([
        5000 + i, name, weighted(SEGMENTS), city, country, region,
        signup.isoformat(),
    ])

write("dim_customer.csv",
      ["CustomerKey", "CustomerName", "Segment", "City", "Country", "Region",
       "SignupDate"],
      customer_rows)

# --------------------------------------------------------------- dim_store
STORES = [
    ("London Flagship", "London", "United Kingdom", "EMEA", "Flagship", "2019-03-11"),
    ("Manchester Arndale", "Manchester", "United Kingdom", "EMEA", "Mall", "2021-06-01"),
    ("Paris Opera", "Paris", "France", "EMEA", "Flagship", "2020-09-15"),
    ("Berlin Mitte", "Berlin", "Germany", "EMEA", "Standard", "2022-02-07"),
    ("Dubai Marina", "Dubai", "United Arab Emirates", "EMEA", "Mall", "2023-01-20"),
    ("New York SoHo", "New York", "United States", "Americas", "Flagship", "2018-11-02"),
    ("Chicago Loop", "Chicago", "United States", "Americas", "Standard", "2021-04-19"),
    ("Toronto Yonge", "Toronto", "Canada", "Americas", "Standard", "2022-08-30"),
    ("Singapore Orchard", "Singapore", "Singapore", "APAC", "Flagship", "2020-01-25"),
    ("Tokyo Shibuya", "Tokyo", "Japan", "APAC", "Mall", "2021-10-08"),
    ("Sydney CBD", "Sydney", "Australia", "APAC", "Standard", "2023-05-16"),
    ("Online Store", "n/a", "n/a", "Online", "E-commerce", "2017-01-01"),
]

store_rows = [[700 + i, n, c, co, r, t, o]
              for i, (n, c, co, r, t, o) in enumerate(STORES, start=1)]

write("dim_store.csv",
      ["StoreKey", "StoreName", "City", "Country", "Region", "StoreType",
       "OpenDate"],
      store_rows)

# -------------------------------------------------------------- fact_sales
# Shape the randomness so the report has something to say:
#   * steady year-on-year growth
#   * Q4 peak, February trough
#   * weekends busier than weekdays
#   * the online store taking a growing share
MONTH_INDEX = {1: 0.82, 2: 0.74, 3: 0.92, 4: 0.95, 5: 1.00, 6: 1.02,
               7: 0.98, 8: 0.93, 9: 1.05, 10: 1.12, 11: 1.38, 12: 1.46}
YEAR_INDEX = {2024: 1.00, 2025: 1.17, 2026: 1.31}
CHANNELS = [("Online", 0.46), ("In-Store", 0.39), ("Partner", 0.15)]
PAYMENTS = [("Credit Card", 0.52), ("Debit Card", 0.24),
            ("Digital Wallet", 0.17), ("Bank Transfer", 0.07)]

weights = []
for row in date_rows:
    d = date.fromisoformat(row[1])
    w = YEAR_INDEX[d.year] * MONTH_INDEX[d.month]
    w *= 1.25 if d.weekday() >= 5 else 1.0
    weights.append(w)

sampled_days = random.choices(date_rows, weights=weights, k=ORDERS)
sampled_days.sort(key=lambda r: r[0])

fact_rows = []
for n, drow in enumerate(sampled_days, start=1):
    date_key = drow[0]
    order_date = drow[1]
    product = random.choice(product_rows)
    customer = random.choice(customer_rows)

    # Online store wins share over time; everyone else shares the rest.
    if random.random() < 0.34 + 0.0002 * n / ORDERS * 500:
        store = store_rows[-1]
    else:
        store = random.choice(store_rows[:-1])

    unit_price = float(product[7])
    unit_cost = float(product[6])

    # Enterprise buys in bulk, consumers buy one or two.
    segment = customer[2]
    if segment == "Enterprise":
        qty = random.randint(3, 14)
    elif segment == "Small Business":
        qty = random.randint(1, 6)
    else:
        qty = random.choices([1, 2, 3], weights=[0.68, 0.24, 0.08])[0]

    discount = random.choices([0.00, 0.05, 0.10, 0.15, 0.20, 0.30],
                              weights=[0.46, 0.18, 0.15, 0.11, 0.07, 0.03])[0]
    if segment == "Enterprise":
        discount = min(0.35, discount + 0.05)

    gross = unit_price * qty
    sales = round(gross * (1 - discount), 2)
    cost = round(unit_cost * qty, 2)
    returned = random.random() < 0.031

    fact_rows.append([
        f"SO-{100000 + n}",
        date_key,
        order_date,
        product[0],
        customer[0],
        store[0],
        qty,
        round(unit_price, 2),
        discount,
        sales,
        cost,
        round(sales - cost, 2),
        weighted(CHANNELS) if store[0] != store_rows[-1][0] else "Online",
        weighted(PAYMENTS),
        "Yes" if returned else "No",
    ])

write("fact_sales.csv",
      ["SalesOrderID", "DateKey", "OrderDate", "ProductKey", "CustomerKey",
       "StoreKey", "Quantity", "UnitPrice", "Discount", "SalesAmount",
       "TotalCost", "Profit", "Channel", "PaymentMethod", "IsReturned"],
      fact_rows)

total = sum(r[9] for r in fact_rows)
profit = sum(r[11] for r in fact_rows)
print(f"\nSales {total:,.0f}   Profit {profit:,.0f} "
      f"({profit / total:.1%})   Orders {len(fact_rows):,}")
