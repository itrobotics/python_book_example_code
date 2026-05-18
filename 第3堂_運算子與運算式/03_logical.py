# 03_logical.py
# 邏輯運算子：and / or / not
# ─────────────────────────────────────────────

# and：兩邊都 True 才 True
print(True and True)    # True
print(True and False)   # False
print(False and True)   # False
print(False and False)  # False

# or：有一邊 True 就 True
print(True or False)    # True
print(False or False)   # False

# not：反轉
print(not True)    # False
print(not False)   # True

# 實際應用
age = 20
has_id = True

# 判斷是否可以進場（滿18且持有證件）
can_enter = age >= 18 and has_id
print(f"可以進場：{can_enter}")

# 判斷成績是否及格或補考通過
score = 55
bonus = 8
passed = score >= 60 or score + bonus >= 60
print(f"通過：{passed}")

# 短路求值（short-circuit evaluation）
# and：左邊為 False，右邊不執行
x = 0
result = x != 0 and (10 / x > 1)   # 不會除以零！
print(result)   # False

# or：左邊為 True，右邊不執行
y = 5
result = y > 0 or (10 / 0 > 1)   # 右邊不執行，不報錯
print(result)   # True

# 判斷範圍的正確寫法
score = 75
print(60 <= score < 90)                    # True（推薦）
print(score >= 60 and score < 90)          # True（等效）
