'''
Author: Lucia Ulate
KUID: 3173287
Date: 4/24/25
Lab: 8
Last modified: 4/24/25
Purpose: Pokemon Class! Takes inputs (EN name, JP name, and Pokedex ID) and returns an object. also has mm to compare pokedex IDs
'''


class Pokemon:
    def __init__(self, name, id, JP):
        self.name = name
        self.id = id
        self.JP = JP


    def __str__(self): #mostly for checks along the way
        return f"[{self.name}, {self.id}, {self.JP}]"
    
    def __repr__(self): #mostly for checks along the way
        return f"[{self.name}, {self.id},{self.JP}]"

#magic meths so that the bst add can do <,>,==,!=,<=,>= when adding :)
    def __lt__(self, other):
        return self.id < other.id
    def __gt__(self, other):
        return self.id > other.id
    def __eq__(self, other):
        return self.id == other.id
    def __le__(self, other):
        return self.id <= other.id
    def __ge__(self, other):
        return self.id >= other.id
    def __ne__(self, other):
        return self.id != other.id