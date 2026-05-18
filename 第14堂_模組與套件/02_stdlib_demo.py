# 02_stdlib_demo.py
# 常用標準函式庫：math / random / datetime / os / sys
# ─────────────────────────────────────────────
import math
import random
import os
import sys
from datetime import datetime, date, timedelta

# ── math ─────────────────────────────────────────
print("=== math ===")
print(f"π = {math.pi:.6f}")
print(f"e = {math.e:.6f}")
print(f"sqrt(2) = {math.sqrt(2):.6f}")
print(f"log2(1024) = {math.log2(1024)}")
print(f"sin(π/6) = {math.sin(math.pi/6):.4f}")
print(f"ceil(3.2) = {math.ceil(3.2)}")
print(f"gcd(48, 18) = {math.gcd(48, 18)}")

# ── random ───────────────────────────────────────
print("\n=== random ===")
random.seed(42)           # 固定亂數種子（可重現）
print(random.randint(1, 10))
print(random.random())    # [0.0, 1.0)
print(random.uniform(1.5, 3.5))

fruits = ["apple", "banana", "cherry", "date"]
print(random.choice(fruits))
random.shuffle(fruits)
print(f"洗牌後：{fruits}")
print(f"抽樣2個：{random.sample(fruits, 2)}")

# ── datetime ─────────────────────────────────────
print("\n=== datetime ===")
now = datetime.now()
print(f"現在：{now}")
print(f"格式化：{now.strftime('%Y年%m月%d日 %H:%M:%S')}")

today = date.today()
print(f"今天：{today}")
print(f"明天：{today + timedelta(days=1)}")
print(f"一週後：{today + timedelta(weeks=1)}")

# ── os ───────────────────────────────────────────
print("\n=== os ===")
print(f"當前目錄：{os.getcwd()}")
print(f"目錄分隔符：{os.sep}")
print(f"換行符：{repr(os.linesep)}")

path = os.path.join("folder", "subfolder", "file.txt")
print(f"路徑組合：{path}")
print(f"basename：{os.path.basename(path)}")
print(f"dirname：{os.path.dirname(path)}")
