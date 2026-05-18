# mymath.py
# 自訂數學工具模組
# ─────────────────────────────────────────────
import math

# 模組層級的常數
PI = math.pi
E  = math.e

def add(a, b):
    """回傳 a + b"""
    return a + b

def sub(a, b):
    """回傳 a - b"""
    return a - b

def circle_area(r):
    """計算圓面積"""
    return PI * r * r

def circle_perimeter(r):
    """計算圓周長"""
    return 2 * PI * r

def is_prime(n):
    """判斷 n 是否為質數"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def primes_up_to(n):
    """回傳不超過 n 的所有質數"""
    return [i for i in range(2, n+1) if is_prime(i)]

def gcd(a, b):
    """輾轉相除法求最大公因數"""
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    """最小公倍數"""
    return a * b // gcd(a, b)

# 只有直接執行此檔案時才跑以下程式碼
if __name__ == "__main__":
    print("mymath 模組自測：")
    print(f"  add(3, 4) = {add(3, 4)}")
    print(f"  is_prime(17) = {is_prime(17)}")
    print(f"  100以內的質數：{primes_up_to(100)}")
