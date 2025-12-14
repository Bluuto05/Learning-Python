'''
Author: Lucia Ulate
KUID: 3173287
Date: 09/18/24
Lab: lab # 2
Last modified: 09/18/24
Purpose: Long division printer ft. Remainder
'''

numer=int(input("Numerator:    "))
denom=int(input("Denominator:   "))

if denom==0:
    print("Sorry, you can't divide by 0   Womp Womp :c")
    
else:
    print(numer,"/",denom,"=", int(numer/denom), "Remainder", numer%denom)