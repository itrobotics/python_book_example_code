# 01_import_ways.py
# import 的四種用法
# ─────────────────────────────────────────────

# 方法一：import 整個模組（推薦）
import math
print(math.pi)
print(math.sqrt(16))
print(math.ceil(3.2))
print(math.floor(3.8))

# 方法二：from ... import ...（只取需要的）
from math import pi, sqrt, factorial
print(pi)
print(sqrt(25))
print(factorial(5))

# 方法三：import ... as ...（取別名）
import random as rnd
import math as m

print(rnd.randint(1, 10))
print(m.log(100, 10))    # log 以10為底

# 方法四：from ... import *（不建議，會污染命名空間）
# from math import *

# 查看模組有哪些內容
print("\nmath 模組的部分內容：")
print([name for name in dir(math) if not name.startswith("_")][:15])
