'''
Author: Lucia Ulate
KUID: 3173287
Date: 04/10/25
Lab: # 6
Last modified: 04/11/25
Purpose: flooder class, takes information from read files, handles all the flood physics, and prints out the results!
'''

class Flooder:
    def __init__(self,map,Srow,Scol,Awater):
        self.map=map #sets the map as the one from readfile
        self.Srow=Srow #sets the start row as the one from readfile
        self.Scol=Scol  #sets the start column as the one from readfile
        self.Awater=Awater #sets the ammount of water as the one from readfile
        self.row_num=len(self.map) #sets the row number as the length of the map
        self.col_num=len(self.map[0]) #sets the column number as the length of the first row of the map
        if self.Srow =="H" or self.Scol=="H":
            print("Invalid starting postion is on high ground!")
            return
        self.flood()



    def flood(self):
        floodmap=[]
        for row in self.map:
            templist=[]
            for character in row:
                templist.append(character) #makes a new list of the map to work with
            floodmap.append(templist) #adds the new list to the floodmap list


        if floodmap[self.Srow][self.Scol]=="H":
            print("Invalid starting postion!")
            return
        else:
            self.rec_flood(floodmap,self.Srow,self.Scol-1) #calls the recursive flood function for "up" move
            self.flood_print()

    def rec_flood(self,map,row,col):
        if  self.Awater<=0: #better water error catch??
            return
        else:
            if row<0 or col<0 or col >=len(self.map[0]) or row>=len(self.map): #error catch just in case its out of bounds or a negative number!
                return
            if map[row][col] != " " : #checks if current postiion is fillable or not
                return
            map[row][col]="~" #current position fill
            self.Awater-=1 #removes water for placing current position

        #recursions:

            self.rec_flood(map, row-1, col) #up
            self.rec_flood(map, row, col+1) #right
            self.rec_flood(map, row+1, col) #down
            self.rec_flood(map, row, col-1) #left
        #im not gonna lie, figuring out these directions took WAAAAY much thought... (im on my third or fourth fix here, theres no way)

            self.print_map=[]
            for row in map:
                self.print_map.append(''.join(row))

    def flood_print(self):
        print(f"Map Size: {self.row_num}, {self.col_num}")
        print(f"Starting Position: {self.Srow}, {self.Scol}")
        for row in self.print_map:
            print(row)
        if self.Awater<=0:
            print("Out of water!")