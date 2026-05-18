# 03_basic_structure.py
# Python 程式的基本骨架：輸入 → 處理 → 輸出
# ─────────────────────────────────────────────

# ── 輸入（Input）────────────────────────────────
name = input("請輸入你的名字：")
year = int(input("請輸入你的出生年（西元）："))

# ── 處理（Process）──────────────────────────────
current_year = 2025
age = current_year - year

# ── 輸出（Output）────────────────────────────────
print(f"你好，{name}！")
print(f"你今年大約 {age} 歲。")
