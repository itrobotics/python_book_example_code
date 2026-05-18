# 04_is_vs_equal.py
# is vs ==：物件識別 vs 值相等
# ─────────────────────────────────────────────

# == 比的是「值相同嗎？」
a = [1, 2, 3]
b = [1, 2, 3]
print(f"a == b: {a == b}")   # True（值相同）
print(f"a is b: {a is b}")   # False（不同物件）

# is 比的是「是同一個物件嗎？」
c = a
print(f"a is c: {a is c}")   # True（同一個物件）

# 什麼時候用 is？→ 只用於 None 判斷
result = None
print(f"\nresult is None: {result is None}")    # True（推薦）
print(f"result == None: {result == None}")      # True（可用但不推薦）

# 小整數快取（CPython 優化，-5 ~ 256）
x = 256
y = 256
print(f"\nx={x}, y={y}: x is y = {x is y}")   # True（快取）

x = 257
y = 257
print(f"x={x}, y={y}: x is y = {x is y}")    # 通常 False（超出快取）

# 字串 interning（短字串也可能被快取）
s1 = "hello"
s2 = "hello"
print(f"\ns1 is s2: {s1 is s2}")   # True（字串 interning）
