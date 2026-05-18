# 01_factorial.py
# 遞迴：階乘 n! = n × (n-1)!
# ─────────────────────────────────────────────

def factorial(n):
    """計算 n 的階乘（遞迴版）"""
    # 終止條件（Base Case）
    if n == 0 or n == 1:
        return 1
    # 遞迴關係式（Recursive Case）
    return n * factorial(n - 1)

# 測試
for i in range(8):
    print(f"{i}! = {factorial(i)}")

# 迴圈版本（比較用）
def factorial_iter(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(f"\n迴圈版 5! = {factorial_iter(5)}")

# 呼叫過程拆解（以 factorial(4) 為例）
print("""
factorial(4)
= 4 × factorial(3)
= 4 × 3 × factorial(2)
= 4 × 3 × 2 × factorial(1)
= 4 × 3 × 2 × 1
= 24
""")

# Python 內建：math.factorial
import math
print(f"math.factorial(10) = {math.factorial(10)}")
