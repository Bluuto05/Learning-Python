'''
Author: Lucia Ulate
KUID: 3173287
Date: 11/14/24
Lab: # 8
Last modified: 11/19/24
Purpose: Python-mon! Gotta Catch'em All
'''

import random #imports the "random" mod from python libraries, making it usable


#Pokedex Print Function works!
def dex_print(pokedex):
    print()
    title="|     ENGLISH     | |     JAPANESE     |"
    print(title.center(15," "))
    print("-"*40)
    counter=-1 #needed
    for item in pokedex:
        if counter!=1:
            print("|",item.center(15," "),"|", end=" ")
            counter+=1
        else:
            print("\n")
            print("|",item.center(15," "), "|",end=" ")
            counter=0
    print()
    
#Translate Function works!
def trans(EN,JP):
    EN_name=input("Write the Pokemon's English Name:    ")
    if EN_name in EN:
        name_index=EN.index(EN_name)
        print(f"Japanese Name: {JP[name_index]}")
        
    else:
        print("WOMP WOMP :c")
        print("That Pokemon isn't in the Pokedex.")
        print("Please try again.")
    print()
    return
    
def quiz(EN,JP,pokedex_dict): #works!
    quiz_name=[random.choice(JP)] #saves the randomized JP to a list so its accessable
    print(f"What is the English name of this Pokemon: {quiz_name[0]}") #prints question
    user_guess=input("Guess: ") #user's guess
    if user_guess in pokedex_dict and pokedex_dict[user_guess]==quiz_name[0]: #checks if the user's guess (EN) is in the dict pokedex and then if their guess' value (JP name) is equal to the one in the dict
        print()
        print("Good Job!")
    else:
        print()
        print("Aw Try Again :c")
    print()
    
'''functions needed for the battle menu option (building teams and battling)'''
def build_team(ENpokedex,size=6,is_unique=False):
    team=[]    
    for slot in range(0,size):
        team.append(random.choice(ENpokedex))
    return team


def battle(team1,team2):
    team1_points=0 #determines overall team winner
    team2_points=0 #determines overall team winner
    coin_flip=[1,2] #for double solibear win condition
    
    for num in range (0, len(team1)):
        title=f"Round {num+1}" #round titles
        print(title.center(14,"+")) #prints round titles
        round_list=[team1[num],team2[num]] #temporary list for the round's contenders
        print(f'{team1[num]} VS {team2[num]}')

        ''' double solibear condition'''
        if team1[num]=="SOLIBEAR" and team2[num]=="SOLIBEAR":
                winner=random.choice(coin_flip)
                if winner== 1:
                    team1_points+=1
                    print("Team 1's SOLIBEAR wins!")
                else:
                    team2_points+=1
                    print("Team 2's SOLIBEAR wins!")
                

                ''' single solibear condition'''
        elif team1[num]=="SOLIBEAR" or team2[num]=="SOLIBEAR":
            if team1[num]== "SOLIBEAR":
                team1_points+=1

            else:
                team2_points+=1
            print("SOLIBEAR Wins!")

            ''' no solibear condition'''
        else:
            winner=random.choice(round_list)
            print(f"{winner} wins!")
            if winner==team1[num]:
                team1_points+=1
            else:
                team2_points+=1
        print()

    print("Battle Results".center(20,"+")) #prints final titles
    if team1_points>team2_points:
        print("Team 1 Wins!".center(20," "))
        title="Team 1"
        print (title.center(12,"+"))
        for pokemon in team1:
            print(pokemon)
    elif team1_points<team2_points:
        print("Team 2 Wins!".center(20," "))
        title="Team 2"
        print (title.center(12,"+"))
        for pokemon in team2:
            print(pokemon)
    else:
        print("It's a Tie!".center(20," "))
    return 

'''actual menu function which uses build_team and battle for the menu stuff'''
def pokemon_battle(ENpokedex):
    #ask about team size and uniqueness (user input)
    
    '''TEAM BUILDING:'''
    team_size=int(input("How many Pokemon per Team?: "))
    team1=build_team(ENpokedex,team_size) #makes the first team
    team2=build_team(ENpokedex,team_size) #makes the second team
    title="Team 1"
    print (title.center(12,"+"))
    for pokemon in team1:
        print(pokemon)
        
    print()
    title="Team 2"
    print (title.center(12,"+"))
    for pokemon in team2:
        print(pokemon)
    print()
    print("-"*20)
    '''TEAMBUILDING END'''
    
    '''BATTLING:'''
    battle(team1,team2)
    print()


#MENU Appearance Function
def main():
    pokedex=[]
    JPpokedex=[]
    ENpokedex=[]
    itemCounter=0 #needed
    poketext=open("pokedex.txt","r")
    for line in poketext:
        line=line.split()
        for item in line:
            if itemCounter!= 1:
                pokedex.append(item)
                ENpokedex.append(item)
                itemCounter+=1
            else:
                pokedex.append(item)
                JPpokedex.append(item)
                itemCounter=0
    pokedex_dict={}
    for index in range(len(ENpokedex)):
        pokedex_dict[ENpokedex[index]]=JPpokedex[index]
        '''builds the pokedex_dict where key(en):value(jp)'''


    print(f'{"Main Menu".center(20,"-")}\n1) Print Pokedex\n2) Translate\n3) Translation Quiz\n4) Pokemon Battle\n5) Exit')
    u_choice=int(input("Choice: "))
    
    while u_choice!=5:
        if u_choice==1: #pokedex print
            print("-"*20)
            print()
            dex_print(pokedex)
            print()
            #bit that repeats:
            print(f'{"Main Menu".center(20,"-")}\n1) Print Pokedex\n2) Translate\n3) Translation Quiz\n4) Pokemon Battle\n5) Exit')
            u_choice=int(input("Choice: "))


        elif u_choice==2: #Translate
            print("-"*20)
            print()
            trans(ENpokedex,JPpokedex)
            #bit that repeats:
            print(f'{"Main Menu".center(20,"-")}\n1) Print Pokedex\n2) Translate\n3) Translation Quiz\n4) Pokemon Battle\n5) Exit')
            u_choice=int(input("Choice: "))

        elif u_choice==3: #Quiz
            print("-"*20)
            print()
            quiz(ENpokedex,JPpokedex,pokedex_dict)
            #bit that repeats:
            print(f'{"Main Menu".center(20,"-")}\n1) Print Pokedex\n2) Translate\n3) Translation Quiz\n4) Pokemon Battle\n5) Exit')
            u_choice=int(input("Choice: "))

        elif u_choice==4: #Battle
            print("-"*20)
            print()
            pokemon_battle(ENpokedex)
            #bit that repeats:
            print(f'{"Main Menu".center(20,"-")}\n1) Print Pokedex\n2) Translate\n3) Translation Quiz\n4) Pokemon Battle\n5) Exit')
            u_choice=int(input("Choice: "))

    poketext.close()
    print("-"*20)
    print()
    print("Bye Bye :3")
    exit()




#---------------ACTUAL CODE THAT RUNS---------------
main()