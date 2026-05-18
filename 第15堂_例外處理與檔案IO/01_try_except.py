# 01_try_except.py
# try-except 基本結構：捕捉並處理例外
# ─────────────────────────────────────────────

# 基本 try-except
try:
    x = int(input("請輸入一個整數："))
    result = 100 / x
    print(f"100 / {x} = {result:.2f}")
except ValueError:
    print("錯誤：請輸入合法的整數！")
except ZeroDivisionError:
    print("錯誤：不能除以零！")

# 捕捉多種例外（用 tuple）
try:
    data = [1, 2, 3]
    idx = int(input("\n請輸入索引："))
    print(f"data[{idx}] = {data[idx]}")
except (ValueError, IndexError) as e:
    print(f"發生錯誤：{type(e).__name__}：{e}")

# 取得例外物件
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"\n捕捉到：{type(e).__name__}: {e}")

# 捕捉所有例外（不推薦過度使用）
try:
    risky_code = int("not a number")
except Exception as e:
    print(f"未預期的錯誤：{e}")
