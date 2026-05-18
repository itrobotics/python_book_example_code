# 07_in_operator.py
# in 和 not in：成員關係判斷
# ─────────────────────────────────────────────

# 字串中的 in
sentence = "Hello, Python World!"
print("Python" in sentence)      # True
print("Java" in sentence)        # False
print("Python" not in sentence)  # False

# 串列中的 in
fruits = ["apple", "banana", "cherry"]
print("apple" in fruits)         # True
print("grape" in fruits)         # False

# 字典中的 in（預設檢查 key）
student = {"name": "Alice", "score": 95, "grade": "A"}
print("name" in student)         # True（key）
print("Alice" in student)        # False（值不會查）
print("Alice" in student.values())  # True（要查值用 .values()）

# 數字範圍判斷（結合 range）
score = 75
if score in range(60, 90):
    print("成績在60-89之間")

# 實用：檢查使用者輸入是否合法
valid_choices = ["y", "n", "yes", "no"]
choice = input("請輸入 y/n：").lower()
if choice in valid_choices:
    print(f"有效輸入：{choice}")
else:
    print("無效輸入")
