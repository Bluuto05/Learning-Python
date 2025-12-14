'''
Author: Lucia Ulate
KUID: 3173287
Date: 03/07/25
Lab: # 4
Last modified: 03/13/25
Purpose: fibbonacci sequence calculator/verifier with recursion'''

def rec_fibb(value,fibb_num=0): #basic fibbonacci sequence calculator
    if value==0:
        return 0
    if value==1:
        return 1
    else:
        fibb_num=rec_fibb(value-1)+rec_fibb(value-2)
        return fibb_num
    
def mode_picker(mode,value): #decides which mode to do and uses the rec fibb func to find the fibb number and print the appropriate outcome
    if mode =='i':
        if value<0:
            print("Invalid Value: Input must be a value greater than or equal to 0.")
        else:
            print(rec_fibb(value))
    if mode=="v":
        i=0
        while value >= rec_fibb(i): #looping until the sequence number is bigger than the value given, shere it stops
            if value == rec_fibb(i): #if its in the sequence, prints that
                return print(f"{rec_fibb(i)} IS in the sequence") 
            else:
                i +=1
        return print(f'{value} is NOT in the sequence') #has looked through all the numbers in the sequence until it didnt find it, and says that
    
def main():
    good=False
    while good is False:
        try:
            info=input("Enter mode and value: ")
            if info[1]=="i" or info[1]=="v":
                mode_picker(info[1],int(info[3:])) #gives the rec function just the i or v and the number after the space (no matter how many digits)
                good=True
            else:
                raise ValueError
        except:
            print("Make sure your input is formatted as properly,")
            print("with a single space between the mode and the value,")
            print("and that you have a valid mode.")
            print("Ex:-v 27")
            
main()