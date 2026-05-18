# 04_assignment_short.py
# 指定運算子（複合賦值）：+= -= *= /= //= %= **=
# ─────────────────────────────────────────────
x = 100
print(f"初始值：{x}")

x += 10    # x = x + 10
print(f"+= 10 → {x}")    # 110

x -= 20    # x = x - 20
print(f"-= 20 → {x}")    # 90

x *= 2     # x = x * 2
print(f"*= 2  → {x}")    # 180

x //= 7    # x = x // 7
print(f"//= 7 → {x}")    # 25

x %= 7     # x = x % 7
print(f"%= 7  → {x}")    # 4

x **= 3    # x = x ** 3
print(f"**= 3 → {x}")    # 64

# 實用場景：累加
total = 0
for i in range(1, 11):
    total += i
print(f"1+2+...+10 = {total}")   # 55
