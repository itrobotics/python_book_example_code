# 04_input_practice.py
# input() 的用法：input() 永遠回傳字串
# ─────────────────────────────────────────────

# 基本用法
name = input("請輸入姓名：")
print(f"你好，{name}！")

# input() 永遠回傳 str，數字要自己轉
age_str = input("請輸入年齡：")
age = int(age_str)          # 手動轉成 int
print(f"再過5年你 {age + 5} 歲")

# 一行寫法（合併）
score = float(input("請輸入分數："))
print(f"分數：{score:.1f}，{'通過' if score >= 60 else '不通過'}")

# 一次輸入多個值（用 split() 分割）
line = input("請輸入兩個整數（空白分隔）：")
a, b = line.split()
a, b = int(a), int(b)
print(f"{a} + {b} = {a + b}")

# 更簡潔的寫法（map + split）
x, y = map(int, input("再輸入兩個整數：").split())
print(f"{x} * {y} = {x * y}")
