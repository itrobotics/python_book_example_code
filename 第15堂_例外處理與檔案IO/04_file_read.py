# 04_file_read.py
# 讀取檔案：read / readline / readlines / for 迴圈
# ─────────────────────────────────────────────
import os

# 先建立測試檔案
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("第一行：Hello, Python!\n")
    f.write("第二行：歡迎學習 Python\n")
    f.write("第三行：檔案讀寫很實用\n")
    f.write("第四行：記得加 encoding='utf-8'\n")
    f.write("第五行：結束\n")

print("=== read()：一次讀全部 ===")
with open("sample.txt", encoding="utf-8") as f:
    content = f.read()
print(content)

print("=== readline()：每次讀一行 ===")
with open("sample.txt", encoding="utf-8") as f:
    line = f.readline()
    while line:
        print(repr(line))
        line = f.readline()

print("\n=== readlines()：讀成串列 ===")
with open("sample.txt", encoding="utf-8") as f:
    lines = f.readlines()
print(f"共 {len(lines)} 行")
for i, line in enumerate(lines, 1):
    print(f"[{i}] {line.strip()}")

print("\n=== for 迴圈逐行走訪（最推薦）===")
with open("sample.txt", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(f"{i:3d}: {line.rstrip()}")

# 清理
os.remove("sample.txt")
print("\n測試檔案已清除")
