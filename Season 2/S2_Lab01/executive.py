'''
Contains an Executive class
Handle sfile I/O and user interaction
Creates a list of board games by extracting the information from input file "gibbons-boardgames.tsv"
'''
#VSCode is silly so all this does is tell the terminal to look at the VSCode files for the files in the code
import os
os.chdir(os.path.dirname(__file__))

from boardgame import BoardGame

class Executive:
    def __init__(self,file):
        try:
            readfile=open(file,"r")
            self._readfile=readfile.readlines()   #assigns a member value (self.readfile) & adds each line of the file as a str to a list
        except:
            raise RuntimeError("Invalid File Name")
        

    
    def Menu1(self): #print from highest to lowest gibbons rating
        temp=[]
        for game in self._gamelist:
            temp.append(game)
        gibbonsSort=sorted(temp, key= lambda game: game.gibbonsrating, reverse=True) #sorts the items in the list by the key game: game.gibbonsrating
        for game in gibbonsSort:
            print(game)
        return

    def Menu2(self): #Print all games from a year
        Uyear=int(input("What year's' games would you like to see?:  "))
        temp=[]
        release=[]
        for game in self._gamelist:
            temp.append(game)
        for game in temp:
            if game.yearpublished==Uyear:
                release.append(game)
        if len(release)==0:
            print("No games found")
        else:
            for game in release:
                print(game)
        return

    def Menu3(self): #Print all games with a weight EQUAL TO OR LOWER than a provided weight
        uweight=float(input("Input your Game's desired weight:  "))
        temp=[]
        weight=[]
        for game in self._gamelist:
            temp.append(game)
        for game in temp:
            if game.avgweight<=uweight:
                weight.append(game)
        if len(weight)==0:
            print("No games found")
        else:
            for game in weight:
                print(game)
        return

    def Menu4(self): #The People VS Dr. Gibbons
        gap=int(input("Input your desired rating difference range: "))
        temp=[]
        gaplist=[]
        for game in self._gamelist:
            temp.append(game)
        for game in temp:
            if abs(game.average-game.gibbonsrating) >= gap:
                gaplist.append(game)
        if len(gaplist)==0:
            print("No games found")
        else:
            for game in gaplist:
                print(game)
        return
        return

    def Menu5(self): #player count
        uplayer=input("Input your Game's desired player count:  ")
        temp=[]
        player=[]
        for game in self._gamelist:
            temp.append(game)
        for game in temp:
            if game.bggbestplayers==uplayer:
                player.append(game)
        if len(player)==0:
            print("No games found")
        else:
            for game in player:
                print(game)
        return

    def Menu6(self):
        print("Exiting... Bye Bye :3")
        exit()

    def UMenu(self):
        print( f'{"="*30} \nWhat Would you like to do?\n1) Print all games highest Gibbons rating to lowest\n2) Print all games from a year\n3) Print all games with a weight equal to or lower than a provided weight\n4) The People VS Dr. Gibbons\n5) Print based on player count\n6) Exit')
        choice=int(input("Pick:  "))
        print(f'{"="*30}')
        if choice==1:
            self.Menu1() #runs option  1
            self.UMenu() 
        elif choice==2:
            self.Menu2() #runs option  2
            self.UMenu() 
        elif choice==3:
            self.Menu3() #runs option  3
            self.UMenu() 
        elif choice==4:
            self.Menu4() #runs option  4
            self.UMenu() 
        elif choice==5:
            self.Menu5() #runs option  5
            self.UMenu() 
        elif choice==6:
            self.Menu6() #runs option  6
            self.UMenu() 
        return

    def run(self):
        gamelist=[]
        counter=0 #counter so that it skips the first line of titles when making the boardgames class list
        for line in self._readfile:
            if counter==0:
                counter+=1
                pass #skips first title line of the file
            else:
                line=line.strip()
                line=line.split("\t")
                ListLine=BoardGame(line[0], float(line[1]), float(line[2]), float(line[3]), int(line[4]), line[5]) #makes a boardgame class w each cat as a member object 
                gamelist.append(ListLine) #adds the boardgame (now a class) into a list
        self._gamelist=gamelist #makes the entire list another object so that its easier to call in other places
        self.UMenu() #runs the user menu