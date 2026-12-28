# Learning Log - notes to my future self

## 28 Dec 2026 - The 15-minute debug (Day 3, for loops)

Question: count how many prices in `[499, 150, 899, 75, 320]` are above 300.

My first code printed **504** instead of **3**.

```python
notebook = prices[0]
for i in prices:
    if notebook > 300:
        notebook = notebook + 1
print(notebook)   # 504 (wrong)
```

I did not get the fix from anyone. I traced my own code round by round and found two mistakes:
1. The `if` checked the counter (`notebook`), not the item the loop was giving me.
2. The counter started at a price (499) instead of 0, "nothing counted yet".

After about 15 minutes I fixed it myself:

```python
count = 0
for value in prices:
    if value > 300:
        count = count + 1
print(count)   # 3
```

### What I learned
- The loop variable (`i`, `value`) holds ONE item at a time and forgets the old one.
- A counter or total is a separate box that remembers between rounds.
- Collect inside the loop, calculate once outside (average = total / len(list)).
- When the output looks strange, trace it round by round in a table.

### Why I am keeping this
I was learning Python for a Data Engineering interview, from zero, while working full time.
The fix was not the important part. Finding the bug myself was. Keep going.
