class Arithmetic:

    # Constructor
    def __init__(self):
        self.Value1 = 0
        self.Value2 = 0

    def Accept(self):
        self.Value1 = int(input("Enter First Number : "))
        self.Value2 = int(input("Enter Second Number : "))

    def Addition(self):
        return self.Value1 + self.Value2

    def Subtraction(self):
        return self.Value1 - self.Value2

    def Multiplication(self):
        return self.Value1 * self.Value2

    def Division(self):
        if self.Value2 == 0:
            return "Division by zero is not possible"
        else:
            return self.Value1 / self.Value2


def main():

    Obj1 = Arithmetic()
    Obj2 = Arithmetic()

    print("Enter values for Object 1")
    Obj1.Accept()

    print("\nAddition :", Obj1.Addition())
    print("Subtraction :", Obj1.Subtraction())
    print("Multiplication :", Obj1.Multiplication())
    print("Division :", Obj1.Division())

    print("\nEnter values for Object 2")
    Obj2.Accept()

    print("\nAddition :", Obj2.Addition())
    print("Subtraction :", Obj2.Subtraction())
    print("Multiplication :", Obj2.Multiplication())
    print("Division :", Obj2.Division())


if __name__ == "__main__":
    main()