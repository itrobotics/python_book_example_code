# 03_return_value.py
# 回傳值：return / 回傳多個值 / 提前回傳
# ─────────────────────────────────────────────

# 基本 return
def add(a, b):
    return a + b

print(add(3, 4))    # 7

# 提前回傳（用在錯誤檢查）
def safe_divide(a, b):
    if b == 0:
        print("錯誤：除數不能為零")
        return None        # 提前回傳
    return a / b

print(safe_divide(10, 2))    # 5.0
print(safe_divide(10, 0))    # None

# 回傳多個值（底層是 Tuple）
def minmax(lst):
    return min(lst), max(lst)

lo, hi = minmax([5, 2, 8, 1, 9])
print(f"最小={lo}, 最大={hi}")

result = minmax([5, 2, 8, 1, 9])
print(type(result))    # <class 'tuple'>
print(result)          # (1, 9)

# 根據條件回傳不同型別（不推薦，但要認識）
def classify(score):
    if score >= 90:
        return "A"
    elif score >= 60:
        return score      # 回傳數字
    else:
        return False

print(classify(95))     # A
print(classify(75))     # 75
print(classify(50))     # False
