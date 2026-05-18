# 03_string_methods.py
# 常用字串方法（不修改原字串，回傳新字串）
# ─────────────────────────────────────────────
s = "  Hello, Python World!  "

# ── 大小寫轉換 ───────────────────────────────────
print(s.upper())       # 全大寫
print(s.lower())       # 全小寫
print("hello world".title())   # 每個單字首字大寫
print("Hello World".swapcase())  # 大小寫互換

# ── 去除空白 ─────────────────────────────────────
print(repr(s.strip()))    # 去除兩端空白
print(repr(s.lstrip()))   # 去除左端
print(repr(s.rstrip()))   # 去除右端

# ── 搜尋 ─────────────────────────────────────────
s2 = "Hello, Python World!"
print(s2.find("Python"))      # 7（找到回傳起始索引）
print(s2.find("Java"))        # -1（找不到）
print(s2.count("o"))          # 2（出現次數）
print("Python" in s2)         # True
print("Java" not in s2)       # True
print(s2.startswith("Hello")) # True
print(s2.endswith("!"))       # True

# ── 取代 ─────────────────────────────────────────
print(s2.replace("Python", "Java"))
print(s2.replace("o", "0"))          # 全部取代
print(s2.replace("o", "0", 1))       # 只取代第1個

# ── 分割與合併 ────────────────────────────────────
csv = "apple,banana,cherry,date"
fruits = csv.split(",")
print(fruits)    # ['apple', 'banana', 'cherry', 'date']

words = "Hello World Python".split()   # 預設按空白分割
print(words)

# join()：把串列合併成字串
joined = ", ".join(fruits)
print(joined)    # apple, banana, cherry, date
path = "/".join(["usr", "local", "bin"])
print(path)      # usr/local/bin

# ── 判斷方法 ─────────────────────────────────────
print("12345".isdigit())    # True
print("hello".isalpha())    # True
print("Hello123".isalnum()) # True
print("  ".isspace())       # True
