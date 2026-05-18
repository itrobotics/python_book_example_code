# 06_args_kwargs_advanced.py
# *args / **kwargs 進階用法：解包傳入
# ─────────────────────────────────────────────

def add(a, b, c):
    return a + b + c

# 用 * 解包串列當作位置引數
nums = [1, 2, 3]
print(add(*nums))       # 6

# 用 ** 解包字典當作關鍵字引數
params = {"a": 10, "b": 20, "c": 30}
print(add(**params))    # 60

# 結合使用
def describe(name, age, city="未知"):
    print(f"{name}，{age} 歲，來自 {city}")

info = {"name": "Alice", "age": 20}
describe(**info)                    # city 用預設值
describe(**info, city="台北")       # 補上 city

# 收集不定數量參數的實際應用
def logger(level, *messages, sep="\n"):
    """多訊息記錄器"""
    print(f"[{level.upper()}]")
    print(sep.join(str(m) for m in messages))

logger("info", "系統啟動", "資料庫連線成功", "服務就緒")
logger("warn", "記憶體使用率偏高", sep=" | ")

# 用 **kwargs 做彈性設定
def create_user(name, **options):
    user = {"name": name}
    user.update(options)
    return user

u1 = create_user("Alice", age=20, role="admin")
u2 = create_user("Bob",   role="user")
print(u1)
print(u2)
