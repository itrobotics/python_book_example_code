# 02_fibonacci.py
# 費氏數列：fib(n) = fib(n-1) + fib(n-2)
# ─────────────────────────────────────────────
import time

# ── 直觀遞迴版（正確但有效能問題）─────────────────
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

print("遞迴版（前15項）：")
for i in range(15):
    print(fib_recursive(i), end=" ")
print()

# 效能測試
start = time.time()
fib_recursive(35)
elapsed = time.time() - start
print(f"\nfib_recursive(35) 耗時：{elapsed:.3f} 秒")

# ── 記憶化（Memoization）版 ───────────────────────
def fib_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]

start = time.time()
print(f"\nfib_memo(35)   = {fib_memo(35)}")
elapsed = time.time() - start
print(f"耗時：{elapsed:.6f} 秒（超快！）")

# ── 使用 functools.lru_cache ───────────────────────
from functools import lru_cache

@lru_cache(maxsize=None)
def fib_cached(n):
    if n <= 1:
        return n
    return fib_cached(n-1) + fib_cached(n-2)

print(f"\nfib_cached(50) = {fib_cached(50)}")

# ── 迴圈版（最佳）────────────────────────────────
def fib_iter(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n+1):
        a, b = b, a + b
    return b

print(f"fib_iter(50)   = {fib_iter(50)}")
