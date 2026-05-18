# 01_arithmetic.py
# 算術運算子：+ - * / // % **
# ─────────────────────────────────────────────
a, b = 17, 5

print(f"{a} + {b}  = {a + b}")    # 22
print(f"{a} - {b}  = {a - b}")    # 12
print(f"{a} * {b}  = {a * b}")    # 85
print(f"{a} / {b}  = {a / b}")    # 3.4   ← 永遠是 float！
print(f"{a} // {b} = {a // b}")   # 3     ← 整除（商）
print(f"{a} % {b}  = {a % b}")    # 2     ← 餘數
print(f"{a} ** {b} = {a ** b}")   # 1419857（17^5）

# / 永遠回傳 float，即使整除
print(10 / 2)      # 5.0，不是 5

# 整除 // 和餘數 % 的組合：分糖果
total = 23
per_person = 7
people = total // per_person   # 每人幾顆
leftover = total % per_person  # 剩幾顆
print(f"{total} 顆糖，每人 {per_person} 顆，可分 {people} 人，剩 {leftover} 顆")

# 負數的整除（向下取整，不是截斷）
print(-17 // 5)   # -4（不是 -3！）
print(-17 % 5)    # 3

# ** 次方
print(2 ** 10)    # 1024
print(9 ** 0.5)   # 3.0（開根號）
