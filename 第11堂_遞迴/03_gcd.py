# 03_gcd.py
# 最大公因數（GCD）：輾轉相除法（Euclidean Algorithm）
# ─────────────────────────────────────────────

def gcd(a, b):
    """輾轉相除法求最大公因數"""
    # 終止條件：b 為 0，a 就是 GCD
    if b == 0:
        return a
    # 遞迴：gcd(a, b) = gcd(b, a % b)
    return gcd(b, a % b)

# 測試
pairs = [(12, 8), (100, 75), (17, 13), (36, 60), (0, 5)]
for a, b in pairs:
    print(f"gcd({a:3d}, {b:3d}) = {gcd(a, b)}")

# 呼叫過程示意
print("\ngcd(48, 18) 的呼叫過程：")
def gcd_trace(a, b, depth=0):
    indent = "  " * depth
    print(f"{indent}gcd({a}, {b})")
    if b == 0:
        print(f"{indent}→ 回傳 {a}")
        return a
    result = gcd_trace(b, a % b, depth + 1)
    print(f"{indent}→ gcd({a}, {b}) = {result}")
    return result

gcd_trace(48, 18)

# 最小公倍數（LCM）
def lcm(a, b):
    return a * b // gcd(a, b)

print(f"\nlcm(12, 8) = {lcm(12, 8)}")
print(f"lcm(4, 6)  = {lcm(4, 6)}")

# Python 內建
import math
print(f"\nmath.gcd(48, 18) = {math.gcd(48, 18)}")
