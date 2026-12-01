square= lambda s: s*s
rectangle= lambda l,b: l*b
triangle= lambda b,h: 0.5*base*h
s=float(input("enter the side of square:"))
l=float(input("enter the length of the rectangle:"))
b=float(input("enter the breadth of the rectangle:"))
base=float(input("enter the base of the triangle:"))
h=float(input("enter the height of the traingle:"))
print(square(s))
print(rectangle(l,b))
print(triangle(base,h))
