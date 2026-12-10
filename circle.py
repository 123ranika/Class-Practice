import math
'''def area(radius):
    return math.pi * radius **2
def circumference(radius):
    return 2* math.pi * radius
if _name_ == '_main_':
    radius = 2
    circle_area = area(radius)
    circle_circumference = area()
    
    import circle
    def main():
        circle_area = circle.area(radius)'''
'''import math

pi = 3  # A 'global' variable
print("Global pi =", pi)

def myfunc():
    pi = 4  # A local variable
    print("Pi in myfunc =", pi)

myfunc()

print("Global pi =", pi)
print("Math pi = ", math.pi)

x = 10'''
'''def blah():
    print(x)
    x=20
blah()'''
'''def blah():
    global x
    print("In blah, x=", x)
    x = 20
print("Initially, x=",x)
print("post-blah,x=",x)

def our_max(first, *rest):
    biggest = first
    for value in rest:
        if value> biggest:
            biggest=value
            return biggest'''
  # cmplt this
def foo(x=42):
    print(x)
def foo2(x,y=10,*z):
    print(x,y,z)
  