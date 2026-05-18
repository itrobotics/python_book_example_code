# 05_ternary.py
# 條件運算式（三元運算子）：value_if_true if condition else value_if_false
# ─────────────────────────────────────────────
score = int(input("請輸入分數："))

# 傳統 if-else
if score >= 60:
    result = "通過"
else:
    result = "不通過"

# 條件運算式（等效）
result = "通過" if score >= 60 else "不通過"
print(result)

# 用在 print 裡
print(f"{'正數' if score > 0 else ('零' if score == 0 else '負數')}")

# 用在函式呼叫
a, b = 10, 20
bigger = a if a > b else b
print(f"較大值：{bigger}")

# 實用：取絕對值
n = int(input("請輸入整數："))
abs_n = n if n >= 0 else -n
print(f"|{n}| = {abs_n}")
# 或直接用內建 abs()
print(f"abs({n}) = {abs(n)}")
