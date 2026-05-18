# 03_type_conversion.py
# 型別轉換：int() / float() / str() / bool()
# ─────────────────────────────────────────────

# int() ← float 會截斷小數（不是四捨五入）
print(int(3.9))    # 3
print(int(3.1))    # 3
print(int(-3.9))   # -3

# int() ← str（字串必須是合法整數）
print(int("42"))   # 42
# print(int("3.14"))  # ValueError：不能直接把小數字串轉 int

# float() ← str
print(float("3.14"))   # 3.14
print(float("1e2"))    # 100.0

# str() ← 任何型別
print(str(100))        # "100"
print(str(3.14))       # "3.14"
print(str(True))       # "True"

# bool() ← 各種型別（重要！）
print(bool(0))         # False
print(bool(1))         # True
print(bool(-99))       # True（非零都是 True）
print(bool(""))        # False（空字串是 False）
print(bool("hello"))   # True
print(bool(None))      # False
print(bool([]))        # False（空串列是 False）
print(bool([1,2,3]))   # True

# 轉換失敗會 raise ValueError
try:
    x = int("hello")
except ValueError as e:
    print(f"轉換失敗：{e}")
