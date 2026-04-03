class A:
    def __init__(self, a):
        self.a = a
    def __lt__(self, other):
        if self.a < other.a:
            print("Object 1 is less than Object 2")
        else:
            print("Object 1 is more than Object 2")
    def __eq__(self, other):
        if self.a == other.a:
            print("Both values are equal")
        else:
            print("The two values are not equal")
        
ob1 = A(4)
ob2 = A(5)
print(ob1.a)
print(ob2.a)
print(ob1 < ob2)
ob3 = A(4)
ob4 = A(4)
print(ob3.a)
print(ob4.a)
print(ob3 == ob4)

