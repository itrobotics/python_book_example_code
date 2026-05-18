# 04_break_continue.py
# break：立刻離開迴圈；continue：跳過本次繼續
# ─────────────────────────────────────────────

# ── break ─────────────────────────────────────────
print("=== break 示範 ===")
for i in range(10):
    if i == 5:
        print(f"  遇到 {i}，break！")
        break
    print(f"  i = {i}")

# 在串列中搜尋
fruits = ["apple", "banana", "cherry", "date"]
target = "cherry"
for fruit in fruits:
    if fruit == target:
        print(f"  找到 {target}！")
        break
else:
    print(f"  沒有找到 {target}")

# ── continue ──────────────────────────────────────
print("\n=== continue 示範 ===")
for i in range(10):
    if i % 2 == 0:
        continue    # 跳過偶數
    print(i, end=" ")   # 只印奇數：1 3 5 7 9
print()

# 過濾空白輸入
data = ["apple", "", "banana", "  ", "cherry"]
result = []
for item in data:
    if not item.strip():
        continue    # 跳過空白
    result.append(item)
print(f"  過濾後：{result}")

# ── while + break ─────────────────────────────────
print("\n=== while + break ===")
while True:             # 無窮迴圈
    cmd = input("指令（q 退出）：")
    if cmd.lower() == "q":
        print("  再見！")
        break
    print(f"  你輸入了：{cmd}")
