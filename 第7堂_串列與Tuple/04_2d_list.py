# 04_2d_list.py
# 二維串列（矩陣）
# ─────────────────────────────────────────────

# 建立 3×3 矩陣
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# 取值：matrix[row][col]
print(matrix[0][0])   # 1（左上角）
print(matrix[1][2])   # 6（第2列第3欄）
print(matrix[2][2])   # 9（右下角）

# 走訪
for row in matrix:
    for val in row:
        print(f"{val:3d}", end="")
    print()

# 修改元素
matrix[1][1] = 99
print(f"\n修改後 matrix[1][1] = {matrix[1][1]}")

# 建立 N×M 的零矩陣（注意：不能用 [[0]*M]*N！）
rows, cols = 3, 4
# 錯誤方式：all rows share same object
# wrong = [[0] * cols] * rows
# 正確方式：
correct = [[0] * cols for _ in range(rows)]
correct[0][0] = 99
print(f"\n正確建立的零矩陣：")
for row in correct:
    print(row)

# 轉置矩陣
transposed = [[matrix[j][i] for j in range(3)] for i in range(3)]
print(f"\n轉置矩陣：")
for row in transposed:
    print(row)
