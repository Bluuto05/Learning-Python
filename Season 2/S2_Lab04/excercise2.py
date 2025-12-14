'''
Author: Lucia Ulate
KUID: 3173287
Date: 03/07/25
Lab: # 4
Last modified: 03/06/25
Purpose: outbreak simulator w/ recursion '''
def Outbreak(day):
    if day==1:
        return 6
    if day==2:
        return 20
    if day==3:
        return 75
    else:
        return Outbreak(day-1)+Outbreak(day-2)+Outbreak(day-3)
    
    
    

def main():
    print("''OUTBREAK!! (O_O)''")
    day=int(input("What day of the outbreak would you like to simulate a sick count for: "))
    while day ==0:
        print("Invalid Day :c")
        day=int(input("What day of the outbreak would you like to simulate a sick count for?"))
    print(f'# of Infected: {Outbreak(day)}')

main()