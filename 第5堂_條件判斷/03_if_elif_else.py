# 03_if_elif_else.py
# if-elif-else：多重條件判斷
# ─────────────────────────────────────────────
score = int(input("請輸入成績（0-100）："))

if score >= 90:
    grade = "A"
    msg = "優秀"
elif score >= 80:
    grade = "B"
    msg = "良好"
elif score >= 70:
    grade = "C"
    msg = "中等"
elif score >= 60:
    grade = "D"
    msg = "及格"
else:
    grade = "F"
    msg = "不及格"

print(f"成績：{score}，等級：{grade}（{msg}）")

# 另一個例子：BMI 判斷
height = float(input("身高（公尺）："))
weight = float(input("體重（公斤）："))
bmi = weight / (height ** 2)

if bmi < 18.5:
    status = "體重過輕"
elif bmi < 24:
    status = "正常範圍"
elif bmi < 27:
    status = "過重"
else:
    status = "肥胖"

print(f"BMI：{bmi:.1f}，{status}")
