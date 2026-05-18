# 01_list_basics.py
# 串列（List）基本概念：建立 / 索引 / 切片
# ─────────────────────────────────────────────

# 建立串列
empty = []
numbers = [10, 20, 30, 40, 50]
mixed  = [1, "hello", 3.14, True, None]   # 可以混不同型別

print(numbers)
print(mixed)
print(type(numbers))   # <class 'list'>

# len()
print(f"長度：{len(numbers)}")   # 5

# 索引（和字串一樣）
print(numbers[0])    # 10（第一個）
print(numbers[-1])   # 50（最後一個）
print(numbers[2])    # 30

# 切片
print(numbers[1:4])   # [20, 30, 40]
print(numbers[:3])    # [10, 20, 30]
print(numbers[2:])    # [30, 40, 50]
print(numbers[::2])   # [10, 30, 50]
print(numbers[::-1])  # [50, 40, 30, 20, 10]（反轉）

# List 是可變的！（和字串不同）
numbers[0] = 99
print(numbers)   # [99, 20, 30, 40, 50]

# 串接與重複
a = [1, 2, 3]
b = [4, 5, 6]
print(a + b)     # [1, 2, 3, 4, 5, 6]
print(a * 3)     # [1, 2, 3, 1, 2, 3, 1, 2, 3]

# in 判斷
print(30 in numbers)       # False（已改成 99）
print(99 in numbers)       # True
