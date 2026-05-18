# 04_string_format.py
# 字串格式化：f-string / format() / %
# ─────────────────────────────────────────────
name = "Joseph"
score = 98.567
rank = 3

# ── f-string（推薦，Python 3.6+）────────────────
print(f"姓名：{name}")
print(f"分數：{score:.2f}")          # 小數點2位
print(f"排名：第 {rank} 名")
print(f"分數乘2：{score * 2:.1f}")   # 大括號內可做運算
print(f"{'通過' if score >= 60 else '不通過'}")

# 格式規格
print(f"{42:08d}")      # 00000042（補零，8位寬）
print(f"{3.14:10.3f}")  # 靠右對齊，寬度10，小數3位
print(f"{'hello':>10}") # 靠右對齊
print(f"{'hello':<10}") # 靠左對齊
print(f"{'hello':^10}") # 置中
print(f"{1234567:,}")   # 1,234,567 千分位

# ── format()（Python 2/3 都能用）────────────────
print("姓名：{}，分數：{:.1f}".format(name, score))
print("{0} 的分數是 {1}，排名第 {2}".format(name, score, rank))
print("{name} 的分數是 {score}".format(name=name, score=score))

# ── % 格式化（舊式，了解即可）────────────────────
print("姓名：%s，分數：%.2f" % (name, score))
print("整數：%d，字串：%s" % (rank, name))
