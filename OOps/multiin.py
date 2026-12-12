class A:
    pass
class B(A):
    pass
class c(A):
    pass 
class D(B,c):
    pass
class E(c):
    pass
class F(D,E):
    pass
print(F.__mro__)
