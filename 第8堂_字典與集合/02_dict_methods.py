# 02_dict_methods.py
# 字典常用方法
# ─────────────────────────────────────────────
inventory = {"apple": 50, "banana": 30, "cherry": 20, "date": 10}

# keys() / values() / items()
print(list(inventory.keys()))
print(list(inventory.values()))
print(list(inventory.items()))

# 走訪
print("\n─ 走訪 ─")
for item, qty in inventory.items():
    print(f"  {item}: {qty} 個")

# update()：批次更新（合併另一個 dict）
new_stock = {"banana": 45, "elderberry": 15}
inventory.update(new_stock)
print(f"\nupdate 後：{inventory}")

# setdefault()：key 不存在才插入
inventory.setdefault("fig", 0)    # fig 不存在，設為 0
inventory.setdefault("apple", 0)  # apple 已存在，不改
print(f"setdefault: {inventory}")

# 統計字元出現次數（經典用法）
text = "hello world"
char_count = {}
for ch in text:
    char_count[ch] = char_count.get(ch, 0) + 1
print(f"\n字元統計：{char_count}")

# 字典生成式（Dict Comprehension）
squares = {x: x**2 for x in range(1, 6)}
print(f"\n平方字典：{squares}")

even_squares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"偶數平方：{even_squares}")

# 反轉 key-value
original = {"a": 1, "b": 2, "c": 3}
reversed_dict = {v: k for k, v in original.items()}
print(f"反轉：{reversed_dict}")
