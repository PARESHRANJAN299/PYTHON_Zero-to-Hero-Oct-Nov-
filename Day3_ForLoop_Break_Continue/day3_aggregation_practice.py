# Day 3 - Aggregation practice (sum, count, average, min, max, filter)
# Solved by Paresh, 28 Dec 2026. Q6-Q10 coming next.

# Q1 - biggest and smallest (min / max with a loop)
temps = [30, 22, 45, 18, 38]
biggest = temps[0]
smallest = temps[0]
for temp in temps:
    if temp > biggest:
        biggest = temp
    elif temp < smallest:   # safe: a new max can never also be a new min
        smallest = temp
print(biggest)    # 45
print(smallest)   # 18

# Q2 - total and count in ONE loop
orders = [250, 600, 150, 900, 400]
orders_total = 0
orders_count = 0
for order in orders:
    orders_total = orders_total + order
    orders_count = orders_count + 1
print(orders_total)   # 2300
print(orders_count)   # 5

# Q3 - average: collect inside the loop, divide ONCE outside
scores = [55, 70, 85, 90]
total = 0
for score in scores:
    total = total + score
average = total / len(scores)
print(average)    # 75.0

# Q4 - highest and lowest price
prices = [499, 150, 899, 75, 320]
highest_price = prices[0]
lowest_price = prices[0]
for price in prices:
    if price > highest_price:
        highest_price = price
    elif price < lowest_price:
        lowest_price = price
print(highest_price)   # 899
print(lowest_price)    # 75

# Q5 - filter + count (prices above 300)
count_above_300 = 0
for price in prices:
    if price > 300:
        count_above_300 = count_above_300 + 1
print(count_above_300)   # 3
