class Circle:

    PI = 3.14

    def __init__(self):
        self.Radius = 0.0
        self.Area = 0.0
        self.Circumference = 0.0

    def Accept(self):
        self.Radius = float(input("Enter Radius : "))

    def CalculateArea(self):
        self.Area = Circle.PI * self.Radius * self.Radius

    def CalculateCircumference(self):
        self.Circumference = 2 * Circle.PI * self.Radius

    def Display(self):
        print("Radius :", self.Radius)
        print("Area :", self.Area)
        print("Circumference :", self.Circumference)
        print()


def main():

    Obj1 = Circle()
    Obj2 = Circle()

    print("Enter details for First Circle")
    Obj1.Accept()
    Obj1.CalculateArea()
    Obj1.CalculateCircumference()

    print("\nEnter details for Second Circle")
    Obj2.Accept()
    Obj2.CalculateArea()
    Obj2.CalculateCircumference()

    print("\nFirst Circle Details")
    Obj1.Display()

    print("Second Circle Details")
    Obj2.Display()


if __name__ == "__main__":
    main()