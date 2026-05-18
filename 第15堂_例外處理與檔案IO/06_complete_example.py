# 06_complete_example.py
# 綜合範例：成績管理系統（檔案讀寫 + 例外處理）
# ─────────────────────────────────────────────
import os
import json

FILENAME = "students.json"

def load_data():
    """從 JSON 檔案載入資料"""
    if not os.path.exists(FILENAME):
        return {}
    try:
        with open(FILENAME, encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"資料檔損毀：{e}，從空資料開始")
        return {}

def save_data(data):
    """儲存資料到 JSON 檔案"""
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_student(data, name, score):
    """新增學生"""
    if not isinstance(score, (int, float)):
        raise TypeError("分數必須是數字")
    if not (0 <= score <= 100):
        raise ValueError(f"分數 {score} 超出範圍（0-100）")
    data[name] = score
    print(f"  新增：{name} = {score}")

def get_grade(score):
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"

def print_report(data):
    """列印成績報表"""
    if not data:
        print("  （無資料）")
        return
    print(f"\n{'姓名':8} {'分數':5} {'等級':3}")
    print("-" * 22)
    for name, score in sorted(data.items(), key=lambda x: x[1], reverse=True):
        print(f"{name:8} {score:5.1f} {get_grade(score):3}")
    scores = list(data.values())
    print("-" * 22)
    print(f"平均：{sum(scores)/len(scores):.1f}，"
          f"最高：{max(scores)}，最低：{min(scores)}")

# ── 主程式 ───────────────────────────────────────
students = load_data()

# 新增學生（帶例外處理）
test_cases = [
    ("Alice", 95), ("Bob", 72), ("Carol", 88),
    ("Dave", 105), ("Eve", "九十"),   # 故意放錯誤資料
]
print("=== 新增學生 ===")
for name, score in test_cases:
    try:
        add_student(students, name, score)
    except (TypeError, ValueError) as e:
        print(f"  跳過 {name}：{e}")

save_data(students)
print(f"\n資料已儲存至 {FILENAME}")

print("\n=== 成績報表 ===")
print_report(students)

# 清理
os.remove(FILENAME)
print(f"\n{FILENAME} 已清除")
