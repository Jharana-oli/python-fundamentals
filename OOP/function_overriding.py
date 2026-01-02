class Shape:
    def area(self):
        print("Common base")
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return  3.14 * self.radius ** 2
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area(self):
        return 0.5 * self.base * self.height
circle = Circle(5)
rectangle = Rectangle(4, 6)
triangle = Triangle(3, 8)
print(f"Circle area: {circle.area():.2f}")
print(f"Rectangle area: {rectangle.area():.2f}")
print(f"Triangle area: {triangle.area():.2f}")
