'''
Q9. Area of a Sector (Part of a Circle)
radius = 10  # cm  
angle = 90   # in degrees  
pi = 3.14159  
# TODO: area = (pi * r^2 * angle) / 360
'''
r=int(input("Enter radius in cm :- "))
angle=int(input("Enter angle in degree:- "))
pi=3.14159
area=(pi * r * r * angle) / 360  
print(f"The Area of sector 'part of circle' is {area} ")
