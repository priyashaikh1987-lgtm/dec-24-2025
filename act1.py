class A:
    def __init__(self,a):
        self.a = a
    def __lt__(self,other):
        if (self.a<other.a):
            return "object 1 is less than object 2"
        else:
            return "object 2 is less than object 1"
    def __eq__(self,other):
        if (self.a == other.a):
            return "both are equal"
        else:
            return "both are not equal"
ob1 = A(2)
ob2 = A(3)
print("the values are ",ob1.a,ob2.a)
print(ob1 < ob2)

ob3 = A(4)
ob4 = A(4)
print("the values are ",ob3.a,ob4.a)
print(ob3 == ob4)