# 05_function_as_object.py
# 函式是物件：指派 / 傳入 / 回傳函式
# ─────────────────────────────────────────────

# 函式可以指派給變數
def add(a, b):
    return a + b

calc = add          # 不是呼叫，是指派
print(calc(3, 4))   # 7
print(type(calc))   # <class 'function'>

# 函式可以當作引數（Higher-order function）
def apply(func, a, b):
    return func(a, b)

def multiply(a, b):
    return a * b

print(apply(add, 3, 4))       # 7
print(apply(multiply, 3, 4))  # 12

# 內建的 map() / filter() / sorted() 都接受函式
nums = [1, 2, 3, 4, 5, 6, 7, 8]

evens = list(filter(lambda x: x % 2 == 0, nums))
print(f"偶數：{evens}")

doubled = list(map(lambda x: x * 2, nums))
print(f"加倍：{doubled}")

# sorted() 的 key 參數
words = ["banana", "apple", "cherry", "date", "elderberry"]
print(sorted(words, key=len))             # 按長度
print(sorted(words, key=lambda w: w[-1])) # 按最後一個字母

# lambda（匿名函式）
square = lambda x: x ** 2
print(square(5))    # 25

# 回傳函式（工廠函式）
def make_multiplier(factor):
    def multiply(x):
        return x * factor   # factor 來自外層作用域（閉包）
    return multiply

times3 = make_multiplier(3)
times5 = make_multiplier(5)
print(times3(10))    # 30
print(times5(10))    # 50
