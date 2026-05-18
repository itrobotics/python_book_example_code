# 07_loop_patterns.py
# 常見迴圈模式：累加 / 計數 / 最大最小 / 搜尋
# ─────────────────────────────────────────────
data = [34, 12, 78, 45, 91, 23, 67, 56, 89, 10]

# ── 累加器模式 ────────────────────────────────────
total = 0
for n in data:
    total += n
print(f"總和：{total}")
print(f"平均：{total / len(data):.2f}")
# 內建：
print(f"sum()：{sum(data)}")

# ── 計數器模式 ────────────────────────────────────
count_over_50 = 0
for n in data:
    if n > 50:
        count_over_50 += 1
print(f"大於50的個數：{count_over_50}")
# 用 sum + 生成式更 Pythonic：
print(f"大於50（生成式）：{sum(1 for n in data if n > 50)}")

# ── 最大/最小搜尋 ─────────────────────────────────
max_val = data[0]
min_val = data[0]
for n in data:
    if n > max_val:
        max_val = n
    if n < min_val:
        min_val = n
print(f"最大值：{max_val}，最小值：{min_val}")
# 內建：
print(f"max()：{max(data)}，min()：{min(data)}")

# ── 搜尋模式 ─────────────────────────────────────
target = 78
found_idx = -1
for i, n in enumerate(data):
    if n == target:
        found_idx = i
        break
if found_idx >= 0:
    print(f"{target} 在索引 {found_idx}")
else:
    print(f"找不到 {target}")

# ── 建立新串列模式（串列生成式）───────────────────
evens = [n for n in data if n % 2 == 0]
doubled = [n * 2 for n in data]
print(f"偶數：{evens}")
print(f"加倍：{doubled}")
