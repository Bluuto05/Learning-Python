'''
Author: Lucia Ulate
KUID: 3173287
Date: 09/18/24
Lab: lab # 2
Last modified: 09/18/24
Purpose: Football Outcome Predictor, where the program helps the user decide on whether or not to place team bets.
'''

tpoint=float(input("How many points is your team favored by?    "))
local=(input("Is it an H (Home) or A (Away) game?   "))
bengal=(input("Is your team the Bengals? Y or N "))

if bengal=="Y" or bengal== "y":
    print(" NO! NEVER!! >:cc")
elif tpoint<=0:
    print(" Don't Bet! :c")
elif tpoint<3:
    if local=="H"or local=="h":
        print(" Highly Risky :/")
    else:
        print(" Don't Bet!")
elif tpoint<7.5:
    if local=="H" or local=="h":
        print(" Good Bet ^-^")
    else:
        print(" Okay Bet! :)")
elif tpoint>=7.5:
    print("   DO ITTTTTTTT!!!  > ᗜ < ")