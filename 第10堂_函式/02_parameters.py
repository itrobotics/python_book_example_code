# 02_parameters.py
# 參數種類：位置 / 預設值 / 關鍵字 / *args / **kwargs
# ─────────────────────────────────────────────

# 位置引數（Positional Arguments）
def introduce(name, age, city):
    print(f"我是 {name}，{age} 歲，來自 {city}")

introduce("Alice", 20, "台北")   # 順序要對
introduce("Bob", 25, "台中")

# 預設值參數（Default Parameters）
def power(base, exp=2):          # exp 有預設值
    return base ** exp

print(power(3))       # 9（exp 用預設值 2）
print(power(3, 3))    # 27
print(power(2, 10))   # 1024

# 關鍵字引數（Keyword Arguments）
introduce(age=20, city="台北", name="Carol")   # 順序無關

# *args：接收任意數量的位置引數（打包成 Tuple）
def my_sum(*args):
    print(f"args = {args}, type = {type(args)}")
    return sum(args)

print(my_sum(1, 2, 3))          # 6
print(my_sum(1, 2, 3, 4, 5))   # 15

# **kwargs：接收任意數量的關鍵字引數（打包成 Dict）
def print_info(**kwargs):
    print(f"kwargs = {kwargs}")
    for key, val in kwargs.items():
        print(f"  {key}: {val}")

print_info(name="Alice", age=20, score=95)

# 混合使用（順序：位置 → *args → 關鍵字 → **kwargs）
def mixed(a, b, *args, keyword="default", **kwargs):
    print(f"a={a}, b={b}, args={args}, keyword={keyword}, kwargs={kwargs}")

mixed(1, 2, 3, 4, keyword="hello", x=10, y=20)
