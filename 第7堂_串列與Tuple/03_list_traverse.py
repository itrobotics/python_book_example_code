# 03_list_traverse.py
# 走訪串列：for / enumerate() / zip()
# ─────────────────────────────────────────────
fruits = ["apple", "banana", "cherry", "date"]

# 基本走訪
for fruit in fruits:
    print(fruit)

# enumerate()：同時取索引和值（推薦！）
print("\n─ enumerate ─")
for i, fruit in enumerate(fruits):
    print(f"[{i}] {fruit}")

# 從 1 開始計數
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")

# zip()：同時走訪多個串列
print("\n─ zip ─")
names  = ["Alice", "Bob", "Carol"]
scores = [95, 87, 92]
grades = ["A", "B", "A"]

for name, score, grade in zip(names, scores, grades):
    print(f"{name}: {score} ({grade})")

# 串列生成式（List Comprehension）
print("\n─ List Comprehension ─")
squares = [x**2 for x in range(1, 11)]
print(f"1~10的平方：{squares}")

evens = [x for x in range(20) if x % 2 == 0]
print(f"20以內的偶數：{evens}")

# 巢狀生成式
matrix = [[i*3+j+1 for j in range(3)] for i in range(3)]
for row in matrix:
    print(row)
