'''
Contains a BoardGame class that sorts the info of each boardgame into an entry
should:
1) get a line of A FILE
2) aplit the line into individual categories
3) assign each category to its corresponding member in the class
'''


class BoardGame:
    def __init__(self, name, gibbonsrating, average, avgweight, yearpublished, bggbestplayers):
        self.name=name
        self.gibbonsrating=(gibbonsrating)
        self.average=(average)
        self.avgweight=(avgweight)
        self.yearpublished=(yearpublished)
        self.bggbestplayers=bggbestplayers
        
    def __lt__(self,other):
        return self.gibbonsrating <= other.gibbonsrating
        
    def __repr__(self):
        #how it looks whenever i want to put smth in lists
        return f'{self.name},{self.gibbonsrating},{self.average},{self.avgweight},{self.yearpublished},{self.bggbestplayers},'

    
    def __str__(self):
        #how it looks whenever  i want to print smth
        return f'{"="*30}\nName: {self.name}\nGibbons Rating:    {self.gibbonsrating}\nBoard Game Geek Average:  {self.average}\nAverage Weight:  {self.avgweight}\nYear Published:  {self.yearpublished}\nBGG Best Players:   {self.bggbestplayers}\n{"="*30}'
        