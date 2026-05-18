# 04_scope.py
# 作用域（Scope）：Local / Global / LEGB 規則
# ─────────────────────────────────────────────

# 區域變數（Local）vs 全域變數（Global）
x = "全域"

def show():
    x = "區域"         # 這是新的區域變數，不影響全域
    print(f"函式內：{x}")

show()
print(f"函式外：{x}")   # 全域

# global 關鍵字：要在函式內修改全域變數
count = 0

def increment():
    global count        # 宣告要使用全域的 count
    count += 1

increment()
increment()
increment()
print(f"count = {count}")   # 3

# LEGB 規則：Local → Enclosing → Global → Built-in
# Enclosing：閉包（外層函式的作用域）
def outer():
    msg = "outer"
    def inner():
        print(f"inner 看到 outer 的 msg：{msg}")   # Enclosing
    inner()

outer()

# nonlocal：在巢狀函式中修改外層變數
def counter():
    n = 0
    def add_one():
        nonlocal n      # 使用外層的 n
        n += 1
        return n
    return add_one

c = counter()
print(c())   # 1
print(c())   # 2
print(c())   # 3
