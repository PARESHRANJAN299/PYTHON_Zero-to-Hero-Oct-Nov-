# ============================================================
# Day 3 — Average practice  |  2026-12-27
# Python Zero to Hero — Paresh Ranjan Rout
# ------------------------------------------------------------
# Average = SUM inside the loop, then DIVIDE once OUTSIDE by len(list).
# (Fill the basket fully first, then weigh it once.)
# ============================================================

# A1 — average score
scores = [40, 60, 80, 100]
total = 0
for score in scores:
    total = total + score
average = total / len(scores)        # divide once, outside
print(average)                       # 70.0

# A2 — average daily sales
daily_sales = [500, 300, 400, 800]
total = 0
for sale in daily_sales:
    total = total + sale
average = total / len(daily_sales)
print(average)                       # 500.0

# ------------------------------------------------------------
# Lessons:
#  - len(list) counts items in the LIST (not len of one number!).
#  - Compute the average ONCE, after the loop (not every iteration).
# ============================================================
