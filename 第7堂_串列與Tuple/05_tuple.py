# 05_tuple.py
# Tuple：不可變的有序序列
# ─────────────────────────────────────────────

# 建立 Tuple
empty = ()
single = (42,)         # 單元素 Tuple 一定要有逗號
coords = (3.5, 7.2)
rgb = (255, 128, 0)
mixed = (1, "hello", True)

print(single)          # (42,)
print(coords)          # (3.5, 7.2)

# Tuple 的操作（和 list 類似，但不可修改）
point = (10, 20, 30)
print(point[0])        # 10
print(point[-1])       # 30
print(point[1:])       # (20, 30)
print(len(point))      # 3
print(30 in point)     # True

# Tuple 不可變！
# point[0] = 99       # TypeError！

# Tuple 拆包（Unpacking）
x, y = (3, 7)
print(f"x={x}, y={y}")

a, b, c = point        # 三個值
print(f"a={a}, b={b}, c={c}")

# 交換變數利用 Tuple 拆包
a, b = 10, 20
a, b = b, a            # 底層是 Tuple 拆包
print(f"交換後 a={a}, b={b}")

# 函式回傳多個值（底層是 Tuple）
def minmax(lst):
    return min(lst), max(lst)

lo, hi = minmax([5, 2, 8, 1, 9])
print(f"最小={lo}, 最大={hi}")

# Tuple vs List：什麼時候用 Tuple？
# - 座標、RGB、資料庫記錄 → 用 Tuple（語意上不應該改）
# - 動態新增/刪除 → 用 List

# Tuple 可以當 dict 的 key（List 不行）
location_map = {
    (0, 0): "原點",
    (1, 0): "右",
    (0, 1): "上",
}
print(location_map[(0, 0)])
