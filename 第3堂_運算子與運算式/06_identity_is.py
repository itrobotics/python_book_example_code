# 06_identity_is.py
# id() 與 is：物件識別（identity）
# ─────────────────────────────────────────────

# id() 回傳物件在記憶體中的位址
a = 1000
b = 1000
print(id(a))
print(id(b))
print(a is b)    # 可能 False（兩個不同物件，值相同但位址不同）

# 小整數快取（-5 ~ 256 被 Python 快取，會是同一個物件）
x = 100
y = 100
print(x is y)    # True（快取範圍內）
print(id(x) == id(y))   # True

# is vs ==
# == 比的是「值相同嗎？」
# is  比的是「是同一個物件嗎？」
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)    # True（值相同）
print(a is b)    # False（不同物件）
print(a is c)    # True（c 指向同一個物件）

# is 的正確用法：只用來判斷 None
result = None
print(result is None)      # True（推薦）
print(result == None)      # True（可用但不推薦）
