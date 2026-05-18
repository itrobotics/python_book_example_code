# 04_nested_if.py
# 巢狀 if：if 裡面再有 if
# ─────────────────────────────────────────────
age = int(input("請輸入年齡："))
has_ticket = input("有票嗎？(y/n)：").lower() == "y"

if age >= 18:
    if has_ticket:
        print("歡迎入場！")
    else:
        print("成年但沒有票，無法入場")
else:
    print("未成年，不能入場")

# 實際上可以用 and 合併條件（更簡潔）
if age >= 18 and has_ticket:
    print("（合併條件）歡迎入場！")

# 三層巢狀（示意，避免過深）
x = int(input("請輸入整數："))
if x > 0:
    if x % 2 == 0:
        if x > 100:
            print(f"{x} 是大於100的正偶數")
        else:
            print(f"{x} 是100以內的正偶數")
    else:
        print(f"{x} 是正奇數")
else:
    print(f"{x} 不是正整數")
