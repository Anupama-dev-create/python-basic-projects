class Shape:
    def area(self):
        pass


class Rectangle(Shape):
    def area(self):
        l = int(input("Enter length: "))
        b = int(input("Enter breadth: "))
        print("Rectangle Area:", l * b)


class Circle(Shape):
    def area(self):
        r = int(input("Enter radius: "))
        print("Circle Area:", 3.14 * r * r)


print("1. Rectangle  2. Circle")
choice = input("Choose shape: ")

if choice == "1":
    obj = Rectangle()
    obj.area()

elif choice == "2":
    obj = Circle()
    obj.area()
