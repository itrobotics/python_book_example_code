# 02_data_types.py
# 五種基本資料型別：int / float / str / bool / None
# ─────────────────────────────────────────────

# ── int（整數）────────────────────────────────────
a = 100
b = -50
big = 1_000_000   # 底線當千分位符（Python 3.6+）
print(a, b, big)
print(type(a))    # <class 'int'>

# ── float（浮點數）────────────────────────────────
f1 = 3.14
f2 = -0.001
f3 = 1.5e3    # 科學記號：1500.0
print(f1, f2, f3)

# 浮點數的精度問題（重要！）
print(0.1 + 0.2)          # 0.30000000000000004（不是 0.3！）
print(round(0.1+0.2, 2))  # 0.3（用 round 解決）

# ── str（字串）────────────────────────────────────
s1 = "雙引號字串"
s2 = '單引號字串'
s3 = """多行
字串
用三個引號"""
print(s1, s2)
print(s3)

# ── bool（布林）──────────────────────────────────
t = True
f = False
print(t, f)
print(type(t))    # <class 'bool'>
print(True + 1)   # 2（True 等於 1）
print(False + 5)  # 5（False 等於 0）

# ── None（空值）──────────────────────────────────
result = None
print(result)
print(type(result))    # <class 'NoneType'>
print(result is None)  # True（判斷 None 用 is，不用 ==）
