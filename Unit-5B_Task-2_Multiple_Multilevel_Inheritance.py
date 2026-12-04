# Multiple Inheritance
class A:
    def show(self):
        print("Class A")

class B:
    def display(self):
        print("Class B")

class C(A, B):
    pass

# Multilevel Inheritance
class D(C):
    def message(self):
        print("Class D")

obj = D()
obj.show()
obj.display()
obj.message()