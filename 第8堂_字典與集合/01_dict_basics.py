# 01_dict_basics.py
# 字典（Dict）基本操作
# ─────────────────────────────────────────────

# 建立字典
empty = {}
student = {"name": "Alice", "age": 20, "score": 95}
mixed_key = {1: "one", "two": 2, (3, 4): "tuple_key"}

print(student)
print(type(student))   # <class 'dict'>

# 取值：d[key]
print(student["name"])     # Alice
print(student["score"])    # 95
# student["height"]        # KeyError！

# get()：安全取值（找不到回傳預設值）
print(student.get("name"))           # Alice
print(student.get("height"))         # None
print(student.get("height", 170))    # 170（預設值）

# 新增與修改：d[key] = value
student["grade"] = "A"               # 新增
student["score"] = 98                # 修改（key已存在）
print(student)

# 刪除
del student["age"]                   # 刪除指定 key
print(student)

removed = student.pop("grade")       # 刪除並回傳值
print(f"被刪的：{removed}，剩下：{student}")

# 判斷 key 是否存在
print("name" in student)             # True
print("age" in student)              # False

# 長度
print(len(student))
