'''
Author: Lucia Ulate
KUID: 3173287
Date: 4/24/25
Lab: 8
Last modified: 4/24/25
Purpose: takes a filename and makes a list of objects for each pokemon
'''

from pokemon import Pokemon
from bst import BinarySearchTree

class FileRead:
    def __init__(self,filename): #constructor for the file read class
        self.poke_list=[]
        self.poke_tree=BinarySearchTree() #makes the bst object
        self.read_file(filename)

    def read_file(self,filename): #needs invalid file handling
            try:
                file=open(filename,"r")  
                file=file.readlines()
                for item in file:
                    temp=[]
                    item=item.strip("\n")
                    item=item.split()
                    temp.append(item[0])
                    temp.append(int(item[1]))
                    temp.append(item[2])
                    self.poke_list.append(Pokemon(item[0],int(item[1]),item[2])) 
                self.create_bst(self.poke_list) #populates it
            except:
                print("File not found")
                print("Please enter a valid file name")
                print("Exiting program")
                exit()

    def create_bst(self,poke_list):
        for poke in poke_list:
                self.poke_tree.add(poke)