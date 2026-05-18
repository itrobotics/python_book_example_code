# 03_set_basics.py
# 集合（Set）：無序、不重複
# ─────────────────────────────────────────────

# 建立集合
s1 = {1, 2, 3, 4, 5}
s2 = set([3, 4, 5, 6, 7])   # 從 list 建立
empty_set = set()             # 空集合（不能用 {} → 那是空 dict）

print(s1)     # 順序不固定
print(s2)
print(type(s1))   # <class 'set'>

# 自動去重複
dupes = {1, 2, 2, 3, 3, 3}
print(dupes)     # {1, 2, 3}

# 從串列去重複
lst = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(lst))
print(f"去重複：{sorted(unique)}")

# 基本操作
s1.add(6)           # 新增
print(f"add(6): {s1}")
s1.discard(99)      # 刪除（不存在不報錯）
s1.remove(1)        # 刪除（不存在會 KeyError）
print(f"remove(1): {s1}")

# in 判斷（比 list 快！）
print(4 in s1)
print(10 in s1)

# ── 集合運算 ─────────────────────────────────────
A = {1, 2, 3, 4, 5}
B = {3, 4, 5, 6, 7}

print(f"\nA = {A}")
print(f"B = {B}")
print(f"聯集 A|B：{A | B}")          # 所有元素
print(f"交集 A&B：{A & B}")          # 共有元素
print(f"差集 A-B：{A - B}")          # 在A不在B
print(f"差集 B-A：{B - A}")          # 在B不在A
print(f"對稱差 A^B：{A ^ B}")        # 只在一邊的

# 子集合判斷
C = {3, 4}
print(f"\nC = {C}")
print(f"C ⊆ A：{C <= A}")       # True，C是A的子集
print(f"A ⊇ C：{A >= C}")       # True，A是C的超集
