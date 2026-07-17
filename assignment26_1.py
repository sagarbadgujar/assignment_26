class Demo:
    # Class variable
    Value = 100

    # Constructor
    def __init__(self, no1, no2):
        self.no1 = no1
        self.no2 = no2

    def Fun(self):
        print("Fun Method")
        print("No1 :", self.no1)
        print("No2 :", self.no2)

    def Gun(self):
        print("Gun Method")
        print("No1 :", self.no1)
        print("No2 :", self.no2)


#  objects
Obj1 = Demo(11, 21)
Obj2 = Demo(51, 101)

# Call 
Obj1.Fun()
Obj2.Fun()
Obj1.Gun()
Obj2.Gun()