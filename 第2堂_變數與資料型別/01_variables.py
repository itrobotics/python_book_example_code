# 01_variables.py
# 變數的基本概念：宣告 / 命名 / type()
# ─────────────────────────────────────────────

# Python 不需要宣告型別，直接賦值
x = 42
name = "Alice"
pi = 3.14
is_ok = True

# type() 查看型別
print(type(x))       # <class 'int'>
print(type(name))    # <class 'str'>
print(type(pi))      # <class 'float'>
print(type(is_ok))   # <class 'bool'>

# 同一個變數可以重新指定不同型別（動態型別）
x = "現在變成字串了"
print(x, type(x))

# 合法命名
student_name = "Bob"    # snake_case（推薦）
score2       = 88
_private     = "底線開頭"

# 非法命名（執行會報錯，示意只寫在注解）
# 2score = 100       # 數字開頭 → 錯誤
# my-var = 1         # 含連字符 → 錯誤
# for = 5            # 關鍵字 → 錯誤

# 多重指定
a = b = c = 0
print(a, b, c)   # 0 0 0

# 同時指定多個變數
x, y, z = 1, 2, 3
print(x, y, z)   # 1 2 3

# 交換兩個變數（Python 獨特語法）
a, b = 10, 20
a, b = b, a
print(a, b)      # 20 10
