from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14159 * (self.radius ** 2)

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

# --- Test ---
if __name__ == "__main__":
    circle = Circle(5)
    rectangle = Rectangle(4, 6)
    print(f"Circle Area: {circle.calculate_area():.2f}")
    print(f"Rectangle Area: {rectangle.calculate_area()}")