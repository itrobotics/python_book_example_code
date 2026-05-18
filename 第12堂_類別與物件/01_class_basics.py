# 01_class_basics.py
# 類別（Class）基本定義與物件建立
# ─────────────────────────────────────────────

class Dog:
    """一個簡單的狗類別"""

    # __init__：建構子，建立物件時自動呼叫
    def __init__(self, name, breed, age):
        self.name  = name    # 實例屬性
        self.breed = breed
        self.age   = age

    # 方法（Method）：第一個參數永遠是 self
    def bark(self):
        print(f"{self.name}：汪汪！")

    def introduce(self):
        print(f"我是 {self.name}，品種是 {self.breed}，{self.age} 歲")

    def birthday(self):
        self.age += 1
        print(f"{self.name} 生日快樂！現在 {self.age} 歲了")

# 建立物件（實例）
dog1 = Dog("小黑", "拉布拉多", 3)
dog2 = Dog("咪咪", "貴賓", 1)

# 呼叫方法
dog1.bark()
dog1.introduce()
dog2.introduce()

# 直接存取屬性
print(f"\ndog1 的名字：{dog1.name}")
dog1.birthday()

# 每個物件都有自己的屬性
print(f"\ndog1.age = {dog1.age}")
print(f"dog2.age = {dog2.age}")

# 查看物件類型
print(f"\ntype(dog1) = {type(dog1)}")
print(f"isinstance(dog1, Dog) = {isinstance(dog1, Dog)}")
