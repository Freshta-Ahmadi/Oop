import math


class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0.0

    def __str__(self):
        return f"{self.name} (area= {self.area():.2})"

    def __repr__(self):
        return f"{self.name}(name= {self.name!r})"

    def __eq__(self, other):
        return self.area() == other.area()

    def __lt__(self, other):
        return self.area() < other.area()


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("circle")
        self.radius = radius

    def area(self):
        return f"{math.pi * self.radius ** 2}"

    def __repr__(self):
        return f"{self.name} (radius: {self.radius})"


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("rectangle")
        self.width = width
        self.height = height

    def area(self):
        return f"{float(self.width * self.height)}"

    def __repr__(self):
        return f"{self.name} (width: {self.width}, height: {self.height}"


class Triangle(Shape):
    def __init__(self, base, height):
        Shape.__init__(self, "triangle")
        self.base = base
        self.height = height

    def area(self):
        return f"{0.5 * self.base * self.height}"

    def __repr__(self):
        return f"{self.name} (base: {self.base}, height: {self.height}) "


c1 = Circle(5)
c2 = Circle(2.5)

r1 = Rectangle(4, 7)
r2 = Rectangle(3, 3)

t1 = Triangle(2, 9)
t2 = Triangle(5, 10)
shapes = [c1, c2, r1, r2, t1, t2]
for shape in shapes:
    print(shape)

sort = sorted(shapes)
for shape in sort:
    print(shape)

print(r2 == t1)
print(c1 == r1)
print(r2 < c1)
print(c2 < t2)
print(c1)
print(repr(c1))
