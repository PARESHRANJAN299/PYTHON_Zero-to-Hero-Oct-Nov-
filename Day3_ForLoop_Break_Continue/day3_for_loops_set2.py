# ============================================================
# Day 3 — For Loops (Practice Set 2)  |  2026-12-27
# Python Zero to Hero — Paresh Ranjan Rout
# ============================================================

# Q1 — print each item
animals = ["cat", "dog", "cow"]
for i in animals:
    print(i)                 # cat / dog / cow

# Q2 — multiply each by 3   (operation asked was ×3, not square)
numbers = [3, 6, 9]
for i in numbers:
    print(i * 3)             # 9, 18, 27

# Q3 — f-string greeting
names = ["Ravi", "Sita", "Arjun"]
for name in names:
    print(f"Welcome, {name}!")   # Welcome, Ravi! / Sita! / Arjun!

# Q4 — f-string with a label
marks = [80, 65, 90]
for mark in marks:
    print(f"Score: {mark} points")   # Score: 80 points ...

# Q5 — total (basket pattern): print ONCE, after the loop
sales = [100, 200, 300]
total = 0                    # empty basket before the loop
for s in sales:              # avoid naming a variable 'sum' (it's a built-in)
    total = total + s
print(total)                 # 600   <- print is OUTSIDE the loop

# ------------------------------------------------------------
# Lessons from set 2:
#  - Check which operation is asked (×3 vs square).
#  - Computer prints EXACTLY what you type (watch spelling: "Score").
#  - print inside the loop = prints every step; outside = prints once.
#  - Don't name variables after built-ins (sum, list, str...).
# ============================================================
