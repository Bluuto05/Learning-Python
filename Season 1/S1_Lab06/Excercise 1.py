'''
Author: Lucia Ulate
KUID: 3173287
Date: 11/03/24
Lab: # 5
Last modified: 11/03/24
Purpose: Number Manipulation Functions Menu
            -Runs various functions for the user to use from a main menu.
            - (Must store everything as INT, nothing can be a STR,) 
'''

#last digit func ||GOOD||
def last_digit(num):
    num=num%10
    #print(num)
    return(num)



#remove last digit func ||GOOD||
def remove_last_digit(num):
    if num<10:
        #print(0)
        return (0)
    else:
        lastnum=last_digit(num)
        num=(num-lastnum)/10
        #print(int(num))
        return(int(num))



#add_digit func ||GOOD||
def add_digit(current_num, new_digit):
    num=current_num*10+new_digit
    #print(num)
    return (num)


#count digits func||GOOD|| (probs the most scuffed one :p)
def count_digits(num):
    if num<=10 and num<100:
       #print(1)
        return (1)
    elif num<=100 and num<1000:
        #print(2)
        return (2)
    elif num<=1000 and num<10000:
        #print(3)
        return (3)
    elif num<=10000 and num<100000:
        #print(4)
        return (4)
    elif num<=100000 and num<1000000:
        #print(5)
        return (5)
    elif num<=1000000 and num<10000000:
        #print(6)
        return (6)


#sum digits func ||GOOD||
def sum_digits(num):
    counter=count_digits(num)
    snum=last_digit(num)
    while counter!=0 :
        num=remove_last_digit(num)
        snum=snum+last_digit(num)
        counter+=-1
    #print(snum)
    return(snum)


#reverse func  ||GOOD||
def reverse(num):
    counter=count_digits(num)
    places=(count_digits(num)-1)
    revnum=last_digit(num)*(10**places) 
    while counter!=1 :
        places+=-1
        num=remove_last_digit(num)
        revnum+=last_digit(num)*(10**places) 
        counter+=-1    
    return revnum

#palindrome func  ||GOOD||
def is_palindrome(num):
    if num==reverse(num):
        return True
    else:
        return False


#print menu func
def print_menu():
    print (f"MAIN MENU \n 1) Count digits \n 2) Sum digits\n 3) Is Palindrome \n 4) Reverse \n 5) Exit")

#main func
def main():
    print()
    print_menu()
    print()
    m_choice=int(input("Choice: "))
    
    if m_choice==1: #Count Digits
        unum=int(input("Number: "))
        print(count_digits(unum))
        main()
    elif m_choice==2: #Sum digits
        unum=int(input("Number: "))
        print(sum_digits(unum)) 
        main()
    elif m_choice==3:  #Palindrome check   
        unum=int(input("Number: "))
        print(is_palindrome(unum))  
        main()        
    elif m_choice==4: #Reverse            
        unum=int(input("Number: "))
        print(reverse(unum))
        main()
    elif m_choice==5: #exit
        print("Bye Bye :)")
        exit()
    return

#actually runs everything:
main()


#okay why did i kinda eat with this one :o
  
            