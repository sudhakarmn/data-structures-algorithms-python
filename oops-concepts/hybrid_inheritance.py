# Base parent class
class A:
    def method_a(self):
        print("Method A")

# Child class B inheriting from A
class B(A):
    def method_b(self):
        print("Method B")

# Child class C also inheriting from A
class C(A):
    def method_c(self):
        print("Method C")

# Child class D inheriting from both B and C (hybrid structure)
class D(B, C):
    def method_d(self):
        print("Method D")

d = D()
d.method_a()  # Output: Method A
d.method_b()  # Output: Method B
d.method_c()  # Output: Method C
d.method_d()  # Output: Method D