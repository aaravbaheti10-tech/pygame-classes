class Shape:
    def __init__(self,color):
        self.color = color
    def showcolor(self):
        print(f"        Color : {self.color}")
class Rectangle(Shape):
    def __init__(self, color, length, width):
        super().__init__(color)
        self.length = length
        self.width = width
    def Area(self):
        print(f"        Area : {self.width * self.length}")
area = Rectangle("blue",5,5)
area.showcolor()
area.Area()