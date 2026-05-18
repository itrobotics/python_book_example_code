# 05_file_write.py
# 寫入檔案：w / a 模式，write / writelines
# ─────────────────────────────────────────────
import os

# ── 寫入（w 模式：覆蓋）─────────────────────────
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")
    f.write("第三行\n")

# 驗證
with open("output.txt", encoding="utf-8") as f:
    print("=== 寫入後 ===")
    print(f.read())

# ── 追加（a 模式：不覆蓋，從尾端加）────────────
with open("output.txt", "a", encoding="utf-8") as f:
    f.write("追加第四行\n")
    f.write("追加第五行\n")

with open("output.txt", encoding="utf-8") as f:
    print("=== 追加後 ===")
    print(f.read())

# ── writelines()：一次寫入串列 ────────────────
lines = [f"項目 {i}\n" for i in range(1, 6)]
with open("list_output.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

# ── 實用：讀取 CSV 並寫入結果 ────────────────────
data = [
    ("Alice", 95, "A"),
    ("Bob",   72, "C"),
    ("Carol", 88, "B"),
    ("Dave",  60, "D"),
]

with open("report.csv", "w", encoding="utf-8") as f:
    f.write("姓名,分數,等級\n")
    for name, score, grade in data:
        f.write(f"{name},{score},{grade}\n")

print("=== report.csv 內容 ===")
with open("report.csv", encoding="utf-8") as f:
    print(f.read())

# 清理
for fname in ["output.txt", "list_output.txt", "report.csv"]:
    os.remove(fname)
print("測試檔案已清除")
