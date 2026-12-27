# ============================================================
# Day 3 — Accumulation (Data Engineering style)  |  2026-12-27
# Python Zero to Hero — Paresh Ranjan Rout
# ------------------------------------------------------------
# Accumulation = build up a result step by step as the loop runs
# (empty "basket" created OUTSIDE the loop, filled INSIDE).
#   - SUM   -> total = total + item     (add the value)
#   - COUNT -> count = count + 1        (add 1 per item)
#   - AVG   -> sum inside, then divide ONCE outside by len()
# ============================================================

# --- Total revenue (SUM) ------------------------------------
orders = [250, 500, 125, 400]
total = 0
for order in orders:
    total = total + order
print(total)                         # 1275

# --- Count records (COUNT) ----------------------------------
rows = [1, 1, 1, 1, 1]
count = 0
for row in rows:
    count = count + 1                # add 1 each item (counting)
print(count)                         # 5

# --- Average order value (SUM inside, DIVIDE once outside) ---
amounts = [100, 200, 300]
total = 0
for item in amounts:
    total = total + item
average = total / len(amounts)       # divide once, AFTER the loop
print(average)                       # 200.0

# --- Counting drill: products -------------------------------
products = ["pen", "book", "bag", "cup", "pen"]
count = 0
for product in products:
    count = count + 1
print(count)                         # 5

# --- Counting drill: logins ---------------------------------
logins = [1, 1, 1, 1, 1, 1, 1]
count = 0
for log in logins:
    count = count + 1
print(count)                         # 7

# ------------------------------------------------------------
# Key lessons:
#  - COUNT adds 1 (not the item); SUM adds the item.
#  - A variable created OUTSIDE the loop keeps its value across
#    repetitions -> that is how it accumulates.
#  - AVERAGE = sum inside the loop, divide once outside by len().
#  - print the result OUTSIDE the loop (once), not inside.
# ============================================================
