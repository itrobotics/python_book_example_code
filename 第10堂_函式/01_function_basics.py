# 01_function_basics.py
# 函式定義與呼叫
# ─────────────────────────────────────────────

# 定義函式：def 函式名稱(參數):
def greet():
    """這是 docstring：函式的說明文字"""
    print("Hello!")

# 呼叫函式
greet()       # Hello!
greet()       # Hello!（可以重複呼叫）

# 帶參數的函式
def greet_name(name):
    print(f"Hello, {name}!")

greet_name("Alice")
greet_name("Bob")

# 帶回傳值的函式
def square(n):
    return n ** 2

result = square(5)
print(f"5^2 = {result}")

# 函式可以沒有 return → 自動回傳 None
def say_hi():
    print("Hi!")

r = say_hi()
print(f"回傳值：{r}")   # None

# 查看 docstring
help(greet)
print(greet.__doc__)
