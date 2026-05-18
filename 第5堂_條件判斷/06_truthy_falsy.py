# 06_truthy_falsy.py
# Truthy / Falsy：Python 對 bool 的隱性轉換
# ─────────────────────────────────────────────

# ── Falsy 值（被視為 False 的值）─────────────────
falsy_values = [0, 0.0, 0j, "", [], (), {}, set(), None, False]
for v in falsy_values:
    print(f"bool({v!r:15}) = {bool(v)}")

print()

# ── Truthy 值（非 Falsy 皆為 True）──────────────
truthy_values = [1, -1, 3.14, "hello", [0], (0,), {"a": 1}, {0}, True]
for v in truthy_values:
    print(f"bool({v!r:15}) = {bool(v)}")

print()

# ── 實用：簡化 if 條件 ──────────────────────────
name = input("請輸入名字（可空白）：")

# 不推薦：
if len(name) > 0:
    print("有輸入名字")

# 推薦（利用 Truthy）：
if name:
    print("有輸入名字（簡潔寫法）")
else:
    print("名字是空的")

# 串列是否為空
data = []
if not data:
    print("data 是空的")
