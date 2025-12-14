'''
Author: Lucia Ulate
KUID: 3173287
Date: 10/09/24
Lab: # 5
Last modified: 10/09/24
Purpose: Rook Path, Asks user ofr the dimensions of a board, and then the coords of a Rook, then displays possible paths for the Rook
'''

#defines board size & Rook's X & Y positions
udimen=int(input("Input the size of your board: "))
if udimen==0:
    print(">:c")
    exit()
else:
    rookx=int(input("What is the Rook's X position?:    "))
    rooky=int(input("What is the Rook's Y position?:    "))


    for row in range(udimen): #prints board of "udimen" size
        for col in range(udimen): #prints a row's individual columns of "udimen" size
            if col==rookx and row==rooky: #if x an y both equal, print R, bcs rook pos
                print("R",end="")
            elif col==rookx:       # if same x, print |, equals vertical paths  
                print("|",end="")
            elif row==rooky: #if same y, print -, equals horizontal paths
                print("-",end="")
            else:
                print("*", end="") #if location doesn't equal R's x or y, print *
        print("")