'''
Author: Lucia Ulate
KUID: 3173287
Date: 04/10/25
Lab: # 6
Last modified: 04/11/25
Purpose: reads a file with name given from above (jesus driver file, if you will), formats all of the necessary variables, and passes it off to flooder. also does error handling!
'''
#VSCode is silly so all this does is tell the terminal to look at the VSCode files for the files in the code
import os
os.chdir(os.path.dirname(__file__))
from flooder import Flooder


class readFile:
    def __init__(self, filename):
        self.filename = filename
        self.Srow=0 #default start row
        self.Scol=0 #default start column
        self.Awater=0
        self.read_file()


    def read_file(self): #needs invalid file handling
        try:
            file=open(self.filename,"r")  
            file=file.readlines()
        except: #filename error handling
            raise RuntimeError("File not found")
        line0=file[0] #takes the first line of the file to find the start row and column
        line0=line0.replace("<","") 
        line0=line0.replace(">","") 
        line0=line0.strip("\n") 
        line0=line0.split(" ") 

        self.Srow=int(line0[0]) #sets the start row
        self.Scol=int(line0[1]) #sets the start column 

        line1=file[1] #takes the second line of the file to find the water ammount
        line1=line1.replace("<","") 
        line1=line1.replace(">","") 
        line1=line1.strip("\n") 
        self.Awater=int(line1) #sets the water ammount
        for _ in range(2):
            file.pop(0) #removes the first three lines to just work on the ACTUAl map bit
        cleaned_map=[]
        for line in file:
            line=line.rstrip("\n")
            cleaned_map.append(line) #cleans the map of the new lines and adds it to a new list
        
#file error handling!! 
        if len(file) <= 1: #total row check
            print("Not enough rows!") 
            return
        if len(file[0]) <=1: #total column check
            print("Not enough columns!")
            return
        
        if self.Srow > len(file): #starting row check
            print("Invalid row starting postion!") 
            return
        if self.Scol > len(file[0]):  #starting column check
            print("Invalid column starting postion!") 
            return
        if self.Srow > len(file) and self.Scol > len(file[0]): #starting row AND column check
            print("Invalid row AND column starting postion!") 
            return

        Flooder(cleaned_map,self.Srow,self.Scol,self.Awater)#sets the map to the rest of the file
