# 05_loop_else.py
# else 子句：迴圈正常結束（沒有 break）才執行
# ─────────────────────────────────────────────

# for-else：找質數
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            print(f"  {n} 可以被 {i} 整除，不是質數")
            break
    else:
        # 迴圈正常結束（沒有 break）→ 沒有找到因數
        print(f"  {n} 是質數")
        return True
    return False

is_prime(7)
is_prime(12)
is_prime(17)

# while-else：搜尋
print()
numbers = [10, 25, 37, 42, 58]
target = 37
idx = 0
while idx < len(numbers):
    if numbers[idx] == target:
        print(f"  在索引 {idx} 找到 {target}")
        break
    idx += 1
else:
    print(f"  找不到 {target}")
