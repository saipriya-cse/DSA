class A:
    def show(self):
        print("class a")
class B(A):
    def show1(self):
        print("class b")
class C(A):
    def show2(self):
        print("class c")
class D(B,C):
    def show3(self):
        print("class d")
d=D()
d.show()
d.show1()
d.show2()
d.show3()