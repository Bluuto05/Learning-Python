'''
Author: Lucia Ulate
KUID: 3173287
Date: 04/10/25
Lab: # 6
Last modified: 04/11/25
Purpose: driver that takes a user inputted file, and hands it off to readfiles to run the program!'''

from readfile import readFile

def main():
    userfile=input("File Name: ")
    print()
    readFile(userfile)
    print("\nDone!")
main()


