'''
Author: Lucia Ulate
KUID: 3173287
Date: 01/31/25
Lab: # 1
Last modified: 02/06/25
Purpose: Contains the main functions, runs the code for the board game sorter
'''

from executive import Executive
def main():
    userfile=input("File Name: ")
    executive=Executive(userfile)
    executive.run()

main()
