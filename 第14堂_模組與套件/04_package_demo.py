# 04_package_demo.py
# 使用自訂套件 mypackage
# ─────────────────────────────────────────────

# 方法一：從套件 import 函式（透過 __init__.py）
from mypackage import add, sub, celsius_to_fahrenheit

print(f"add(5, 3) = {add(5, 3)}")
print(f"sub(10, 4) = {sub(10, 4)}")
print(f"100°C = {celsius_to_fahrenheit(100):.1f}°F")

# 方法二：直接 import 子模組
from mypackage import calculator, converter

print(f"\nmul(7, 8) = {calculator.mul(7, 8)}")
print(f"div(22, 7) = {calculator.div(22, 7):.4f}")
print(f"37°C = {converter.celsius_to_fahrenheit(37):.1f}°F")

# 查看套件版本
import mypackage
print(f"\nmypackage version: {mypackage.__version__}")
