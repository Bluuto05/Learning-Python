'''
Author: Lucia Ulate
KUID: 3173287
Date: 10/02/24
Lab: # 4
Last modified: 10/06/24
Purpose: Grocery List Program (Add Items, Cross out items, Print item list & Exit)
'''

#define list
grocery=[]

#main menu
while True:
    menu=True
    submenu=False
    lcounter=1
    while menu==True:
        print()
        print()
        print()
        print("Welcome to your Shopping List!")
        print(" 1)  Add item")
        print(" 2)  Check off item")
        print(" 3)  Print List")
        print(" 4)  Exit")
        submenu=True
        menu=False
        
#submenu
    while submenu==True:
        uchoice=int(input("Enter a choice:  "))
        print("")
        menu=False
        
    #Add item (good)
        if uchoice==1:
            uitem=input("Item Name:  ")
            grocery.append(uitem)
            menu=True
            submenu=False
        

    #check off/delete item (GOOD)
        elif uchoice==2:
            crossitem=int(input("Cross Out Item Number:  "))-1
            first=grocery[crossitem][0]
            last=grocery[crossitem][-1]
            dash=""
            for i in range(len(grocery[crossitem])-2):
                dash+="-"
            dasheditem=(first+dash+last)
            grocery.insert(crossitem+1, dasheditem)
            grocery.pop(crossitem)
        
            menu=True
            submenu=False

    #Print List (good)
        elif uchoice==3:
            print("Here is your list:")
            for item in grocery:
                print(f"{lcounter}) {item}")
                lcounter=lcounter+1
            menu=True
            submenu=False
            
        #exit (good)
        elif uchoice==4:
            print("terminating... :3")
            print()
            exit()