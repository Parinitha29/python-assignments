import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def view(self):
        return f"({self.x}, {self.y})"

    def distance_from_origin(self):
        return math.sqrt(self.x**2 + self.y**2)

    def distance_to(self, other_point):
        return math.sqrt((self.x - other_point.x)**2 + (self.y - other_point.y)**2)


class Line:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def __str__(self):
        return f"{self.a}x + {self.b}y + {self.c} = 0"

    def is_point_on_line(self, point):
        return self.a * point.x + self.b * point.y + self.c == 0

    def distance_from_point(self, point):
        numerator = abs(self.a * point.x + self.b * point.y + self.c)
        denominator = math.sqrt(self.a**2 + self.b**2)
        return numerator / denominator


if __name__ == "__main__":
    p1 = Point(3, 4)
    p2 = Point(6, 8)

    print("Point 1:", p1.view())
    print("Point 2:", p2.view())

    print("Distance between points:", p1.distance_to(p2))
    print("Distance from origin:", p1.distance_from_origin())

    line = Line(1, -1, -1)  # x - y - 1 = 0

    print("Line equation:", line)
    print("Is Point 1 on the line?", line.is_point_on_line(p1))
    print("Distance from Point 1 to line:", line.distance_from_point(p1))