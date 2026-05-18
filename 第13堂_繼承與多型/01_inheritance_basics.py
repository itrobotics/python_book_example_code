# 01_inheritance_basics.py
# 基本繼承語法：class 子類別(父類別)
# ─────────────────────────────────────────────

class Animal:
    """父類別：動物"""

    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        print(f"{self.name} 說：{self.sound}")

    def describe(self):
        print(f"我是一隻動物，名字叫 {self.name}")

class Dog(Animal):
    """子類別：狗，繼承 Animal"""

    def __init__(self, name, breed):
        super().__init__(name, "汪汪！")  # 呼叫父類別的 __init__
        self.breed = breed

    def fetch(self):
        print(f"{self.name} 去撿球！")

class Cat(Animal):
    """子類別：貓，繼承 Animal"""

    def __init__(self, name):
        super().__init__(name, "喵～")

    def purr(self):
        print(f"{self.name} 在打呼嚕...")

# 測試
dog = Dog("小黑", "拉布拉多")
cat = Cat("咪咪")

dog.speak()          # 繼承自 Animal
dog.describe()       # 繼承自 Animal
dog.fetch()          # Dog 自己的方法

cat.speak()          # 繼承自 Animal
cat.purr()           # Cat 自己的方法

# 繼承關係
print(f"\nisinstance(dog, Dog):    {isinstance(dog, Dog)}")
print(f"isinstance(dog, Animal): {isinstance(dog, Animal)}")
print(f"isinstance(cat, Dog):    {isinstance(cat, Dog)}")
print(f"issubclass(Dog, Animal): {issubclass(Dog, Animal)}")
