# 02_comparison.py
# 關係運算子：== != > < >= <=
# ─────────────────────────────────────────────
a, b = 10, 20

print(a == b)   # False
print(a != b)   # True
print(a > b)    # False
print(a < b)    # True
print(a >= 10)  # True
print(a <= 9)   # False

# 結果是 bool 型別
result = (a < b)
print(type(result))   # <class 'bool'>

# == 是比較值，= 是賦值（最常見的錯誤）
x = 5         # 賦值
if x == 5:    # 比較
    print("x 等於 5")

# 字串也能比較（按字母序）
print("apple" < "banana")   # True
print("z" > "a")            # True

# 鏈式比較（Python 特有，C++ 沒有）
score = 85
print(60 <= score <= 100)   # True（等同於 score>=60 and score<=100）
print(0 < 5 < 10 < 100)    # True
