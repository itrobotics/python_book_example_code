# 01_string_basics.py
# 字串基本操作：建立 / len() / 串接 / 重複
# ─────────────────────────────────────────────
s = "Hello, Python!"

# len() 字串長度
print(len(s))        # 14

# 串接 +（兩個 str 才能 +）
greeting = "Hello" + ", " + "World!"
print(greeting)

# 重複 *
line = "-" * 30
print(line)
print("ha" * 3)    # hahaha

# 字串不可變（Immutable）
# s[0] = "h"    # TypeError：不能修改

# 跳脫字元
print("第一行\n第二行")     # \n 換行
print("A\tB\tC")            # \t Tab
print("他說：\"你好\"")     # \" 雙引號
print('It\'s OK')           # \' 單引號
print("C:\\Users\\Python")  # \\ 反斜線

# 原始字串（raw string）：\ 不轉義
path = r"C:\Users\Python\hello.py"
print(path)
