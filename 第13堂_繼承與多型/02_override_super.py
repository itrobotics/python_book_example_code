# 02_override_super.py
# 覆寫（Override）與 super()
# ─────────────────────────────────────────────

class Shape:
    def __init__(self, color="白色"):
        self.color = color

    def area(self):
        return 0     # 父類別的預設實作（應該被覆寫）

    def describe(self):
        print(f"顏色：{self.color}，面積：{self.area():.2f}")

class Circle(Shape):
    def __init__(self, radius, color="白色"):
        super().__init__(color)      # 呼叫父類別 __init__
        self.radius = radius

    def area(self):                  # 覆寫父類別的 area()
        import math
        return math.pi * self.radius ** 2

    def describe(self):
        super().describe()           # 先呼叫父類別的 describe
        print(f"半徑：{self.radius}")

class Rectangle(Shape):
    def __init__(self, width, height, color="白色"):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Triangle(Shape):
    def __init__(self, base, height, color="白色"):
        super().__init__(color)
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

# 測試
c = Circle(5, "紅色")
r = Rectangle(4, 6, "藍色")
t = Triangle(3, 8)

for shape in [c, r, t]:
    shape.describe()
    print()
