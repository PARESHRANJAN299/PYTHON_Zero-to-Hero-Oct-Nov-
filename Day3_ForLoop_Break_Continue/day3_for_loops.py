# ============================================================
# Day 3 — For Loops (Practice)  |  2026-12-27
# Python Zero to Hero — Paresh Ranjan Rout
# ============================================================
# A for loop: go through a list ONE item at a time and do
# something with each item.
#   - The LIST decides how many times the loop runs (= no. of items)
#   - The CODE inside decides WHAT happens each time
#   - Rule: "Calculate -> Show it (print) or Save it (variable)"
# ============================================================

# --- Example ------------------------------------------------
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(fruit)              # apple / banana / mango

# --- Q1: print each item ------------------------------------
cities = ["Mumbai", "Delhi", "Bengaluru"]
for i in cities:
    print(i)                  # use i (current item), NOT cities (whole list)

# --- Q2: add 10 to each -------------------------------------
numbers = [5, 10, 15]
for i in numbers:
    new_number = i + 10
    print(new_number)         # 15, 20, 25

# --- Q3: join text with each (f-string) ---------------------
names = ["Asha", "Ben", "Lisa"]
for name in names:
    print(f"Hi, {name}")      # Hi, Asha / Hi, Ben / Hi, Lisa

# --- Q4: each with a symbol ---------------------------------
prices = [50, 120, 300]
for i in prices:
    print(f"\u20b9{i}")       # ₹50, ₹120, ₹300

# --- Q5: square each ----------------------------------------
nums = [2, 4, 6]
for i in nums:
    squared_num = i * i
    print(squared_num)        # 4, 16, 36

# --- Bonus: running total (the "basket" pattern) ------------
data = [120, 300, 10]
result = 0                    # empty basket BEFORE the loop
for item in data:
    result = result + item    # add each item into the basket
print(result)                 # 430

# ============================================================
# Key lessons:
# 1. Loop variable (i) = current item; list name = whole box.
# 2. Calculate -> Show it or Save it, else the result is lost.
# 3. for loop runs once per item (list length decides count).
# 4. for = Python counts; while = you steer with a condition.
# 5. f-strings: f"Hi, {name}".  Meaningful names: squared_num.
# ============================================================
