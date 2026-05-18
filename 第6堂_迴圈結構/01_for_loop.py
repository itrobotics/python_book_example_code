# 01_for_loop.py
# for 迴圈：走訪任何序列
# ─────────────────────────────────────────────

# 走訪字串
for ch in "Python":
    print(ch, end=" ")
print()   # 換行

# 走訪串列
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"  水果：{fruit}")

# 走訪 Tuple
for x in (10, 20, 30):
    print(x, end=" ")
print()

# 走訪字典（預設走訪 key）
info = {"name": "Alice", "age": 20, "score": 95}
for key in info:
    print(f"  {key}: {info[key]}")

# 同時走訪 key 和 value
for key, value in info.items():
    print(f"  {key} → {value}")
