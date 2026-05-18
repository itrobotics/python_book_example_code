# 03_polymorphism.py
# 多型（Polymorphism）：同一個介面，不同行為
# ─────────────────────────────────────────────
import math

class Shape:
    def area(self):
        raise NotImplementedError("子類別必須實作 area()")

    def perimeter(self):
        raise NotImplementedError("子類別必須實作 perimeter()")

    def __str__(self):
        return f"{type(self).__name__}（面積={self.area():.2f}，周長={self.perimeter():.2f}）"

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return math.pi * self.r ** 2
    def perimeter(self):
        return 2 * math.pi * self.r

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h
    def perimeter(self):
        return 2 * (self.w + self.h)

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c
    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s-self.a) * (s-self.b) * (s-self.c))
    def perimeter(self):
        return self.a + self.b + self.c

# 多型的威力：用同一個函式處理不同類型的物件
def print_shape_info(shape: Shape):
    """不管傳入什麼形狀，都能正確呼叫"""
    print(shape)

shapes = [
    Circle(5),
    Rectangle(4, 6),
    Triangle(3, 4, 5),
    Circle(3),
    Rectangle(10, 2),
]

for s in shapes:
    print_shape_info(s)

# 計算總面積
total = sum(s.area() for s in shapes)
print(f"\n所有形狀的總面積：{total:.2f}")

# 找最大面積的形狀
largest = max(shapes, key=lambda s: s.area())
print(f"最大的形狀：{largest}")
