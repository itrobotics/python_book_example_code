# 06_nested_loop.py
# 巢狀迴圈：九九乘法表 / 矩陣走訪
# ─────────────────────────────────────────────

# 九九乘法表
print("=== 九九乘法表 ===")
for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i}×{j}={i*j:2d}", end="  ")
    print()   # 換行

# 只印右上三角
print("\n=== 右上三角 ===")
for i in range(1, 10):
    for j in range(i, 10):
        print(f"{i}×{j}={i*j:2d}", end="  ")
    print()

# 走訪二維串列（矩陣）
print("\n=== 矩陣走訪 ===")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for row in matrix:
    for val in row:
        print(f"{val:3d}", end="")
    print()

# 星號三角形
print("\n=== 星號三角形 ===")
n = 5
for i in range(1, n+1):
    print("*" * i)

# 倒三角
for i in range(n, 0, -1):
    print("*" * i)
