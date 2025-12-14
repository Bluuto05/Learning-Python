'''
Author: Lucia Ulate
KUID: 3173287
Date: 03/07/25
Lab: # 4
Last modified: 03/07/25
Purpose:  factorial number calculator w recursion'''

def rec_factorial(base, power):
    if power==0:
        return 1 #anything to the power of 1 is zero
    if power>1:
        return (base * rec_factorial(base,power-1))
    else: 
        return base #returns final calculation
    
        
def main():
    base=int(input("Enter a Base: "))
    power=int(input("Enter a Power: "))
    while power<0:
        print("Exponent must be 0 or greater")
        power=int(input("Enter a Power: "))    
    print(f'Answer: {rec_factorial(base,power)}')

main()