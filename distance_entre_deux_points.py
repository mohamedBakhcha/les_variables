from math import sqrt
try:
    x1= float(input("x1 : "))
    y1= float(input("y1 : "))
    x2= float(input("x2 : "))
    y2= float(input("y2 : "))
    print(f"{sqrt((x2 - x1)**2 + (y2 - y1)**2):.2f}")
except:
    print("values inesrted need to be valid numbers")