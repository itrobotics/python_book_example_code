# 03_custom_module.py
# 使用自訂模組 mymath（和 mymath.py 放在同目錄）
# ─────────────────────────────────────────────
import mymath

print(f"add(3, 4) = {mymath.add(3, 4)}")
print(f"sub(10, 3) = {mymath.sub(10, 3)}")
print(f"circle_area(5) = {mymath.circle_area(5):.4f}")
print(f"is_prime(17) = {mymath.is_prime(17)}")
print(f"is_prime(18) = {mymath.is_prime(18)}")
print(f"PI = {mymath.PI}")

# 也可以這樣 import
from mymath import add, is_prime
print(f"\nadd(100, 200) = {add(100, 200)}")
print(f"is_prime(97) = {is_prime(97)}")
