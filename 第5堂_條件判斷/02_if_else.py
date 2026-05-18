# 02_if_else.py
# if-else：二選一
# ─────────────────────────────────────────────
score = int(input("請輸入分數："))

if score >= 60:
    print("通過")
    grade = "pass"
else:
    print("不通過")
    grade = "fail"

print(f"結果：{grade}")

# 巢狀應用：判斷正負零
n = int(input("請輸入一個整數："))
if n > 0:
    print("正數")
else:
    print("非正數")
