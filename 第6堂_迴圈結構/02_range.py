# 02_range.py
# range()：產生整數序列
# ─────────────────────────────────────────────

# range(stop)：0 到 stop-1
for i in range(5):
    print(i, end=" ")   # 0 1 2 3 4
print()

# range(start, stop)：start 到 stop-1
for i in range(1, 6):
    print(i, end=" ")   # 1 2 3 4 5
print()

# range(start, stop, step)：指定步進
for i in range(0, 20, 3):
    print(i, end=" ")   # 0 3 6 9 12 15 18
print()

# 負步進（倒數）
for i in range(10, 0, -1):
    print(i, end=" ")   # 10 9 8 7 6 5 4 3 2 1
print()

# range 轉成 list
print(list(range(1, 11)))       # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list(range(0, 100, 10)))  # [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]

# 常用：走訪索引
fruits = ["apple", "banana", "cherry"]
for i in range(len(fruits)):
    print(f"  [{i}] {fruits[i]}")
