# 02_print_format.py
# print() 的三種進階用法：sep / end / f-string
# ─────────────────────────────────────────────

# ── sep：改變分隔符號（預設是空格）────────────
print("apple", "banana", "cherry")               # 預設空格
print("apple", "banana", "cherry", sep=", ")     # 逗號分隔
print("2025", "05", "18", sep="-")               # 日期格式
print("a", "b", "c", sep="")                     # 無分隔

# ── end：改變結尾字元（預設是換行 \n）────────────
print("第一行", end=" ")   # 不換行，結尾是空格
print("接在後面")           # 這行會接在同一行

print("loading", end="")
print(".", end="")
print(".", end="")
print(".")                  # loading...

# ── f-string：最現代的字串格式化方法 ─────────────
name = "Joseph"
score = 98
print(f"學生：{name}，分數：{score}")
print(f"分數加10分後：{score + 10}")       # 大括號內可以放運算式
print(f"{'通過' if score >= 60 else '補考'}")  # 甚至可以放條件判斷

# 格式控制
pi = 3.14159265
print(f"圓周率（小數2位）：{pi:.2f}")
print(f"圓周率（小數4位）：{pi:.4f}")
total = 1234567
print(f"金額（千分位）：{total:,}")
