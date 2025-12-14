'''
Author: Lucia Ulate
KUID: 3173287
Date: 09/25/24
Lab: # 3
Last modified: 09/25/24
Purpose: Program that makes the user guess a secret word.
'''
secret = "bringcoffee"
guess_count = 0

print("Guess the secret word!")

while True:
    guess_count += 1
    uguess = input("Your guess:")
    if uguess.lower ==secret or uguess == secret:
        print("Congratulations! You guessed the secret word!")
        print("Number of Guesses:", guess_count)
        break
        
    if len(uguess) > len(secret):
        print("Too many characters!")
        
    elif len(uguess) < len(secret):
        print("Not enough characters!")
        
    else:
        lcorrect = 0
        for i in range(len(secret)):
             if uguess[i].lower() == secret[i]:
                lcorrect += 1
                
        print("Correct letters:", lcorrect)            
        
    