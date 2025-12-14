'''
Author: Lucia Ulate
KUID: 3173287
Date: 12/02/24
Lab: # 9
Last modified: 12/02/24
Purpose: Defining Circle type and Creating a Driver
'''
from math import pi
from circles import Circle

#function that asks the user for their circle info and creates a circle w/ that
def circle_create():
    print()
    print("Build Your Circle!")
    radius= float(input("Radius:  "))
    xpos=float(input("X Position:  "))
    ypos= float(input("Y Position:  "))
    name=input("Circle Name:  ")
    print()
    return Circle(radius, xpos, ypos, name)

#function to print the circle info 
def print_circle_info(circ):
    print()
    print(f'Information for {circ.name}:')
    print(f"Location: ({circ.xpos},{circ.ypos})")
    print(f'Diameter: {circ.radius*2}')
    print(f"Area: {circ.get_area()}")
    print(f"Circumference: {circ.get_circumference()}")
    print(f"Distance to the Origin: {circ.dist_to_origin()}")
    
#main function,creates 2 circles (w/ user info) prints the info for both, how far apart they are, and if they overlap or contain each other.
def main():
    circle_1=circle_create()
    circle_2=circle_create()  
    print_circle_info(circle_1)  
    print_circle_info(circle_2)
    print()
    #finds the distance of both circles and prints how many units they are apart

    dist_circle_1=circle_1.dist_to_origin()
    dist_circle_2=circle_2.dist_to_origin()
    print(f"Circles are {abs(dist_circle_1-dist_circle_2)} apart.")
    
    #finds which of the circles/if the circles overlap and prints the outcome
    if circle_1.is_inside(circle_2)==True:
        print()
        print(f'{circle_1.name} is inside {circle_2.name}')
    elif circle_2.is_inside(circle_1)==True:
        print()
        print(f'{circle_2.name} is inside {circle_1.name}')
    else:
        print()
        print("Neither circle is inside the other.")
    
    #finds if both circles overlaps and prints the outcome
    if circle_1.is_overlap(circle_2)==True:
        print()
        print(f'{circle_1.name} and {circle_2.name} overlap.')
    else:
        print()
        print(f'{circle_1.name} and {circle_2.name} DO NOT overlap.')
        
main()
