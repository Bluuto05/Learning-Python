'''
Author: Lucia Ulate
KUID: 3173287
Date: 09/25/24
Lab: # 3
Last modified: 09/29/24
Purpose: Asterisk Triangle Maker
'''

urow=int(input("How many rows?:  "))
simp= "*"
if urow <= 0:
    print("Please input a value greater than 0 :)")
else:
    print("Here is your triangle:")
    for row in range(1,urow+1):
            print(simp*row)
            urow=urow+1