'''
Author: Lucia Ulate
KUID: 3173287
Date: 12/10/24
Lab: 10
Last modified: 12/10/24
Purpose: Grabs Drivers License Records from a file and the user interacts with the data.
'''
from dmv import DMV

def main():
    myDMV = DMV(input("What's the Name of your file?    "))
    myDMV.run()

if __name__ == "__main__":
    main()

