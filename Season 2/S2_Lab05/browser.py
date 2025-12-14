'''
Author: Lucia Ulate
KUID: 3173287
Date: 03/28/25
Lab: # 5
Last modified: 04/03/25
Purpose: reads a browser history from a file and mimics the behavior of a web browser's back button '''

from linkedList import LinkedList

class webBrowser:
    def __init__(self):
        self.browserHistory=LinkedList() #browserHistory is basically the name of our list
        self.current=0
        
    def navigate_to(self,link): #not sure if this works but anyways
        if self.browserHistory.length()==0:
            self.browserHistory.insert(link,0) #front insert
            #dont have to update current as its already here
        elif self.browserHistory.length()-1==self.current: 
            self.browserHistory.insert(link,self.current+1) #next index insert
            self.current+=1 #updates current to the new spot
        else:
            self.browserHistory.insert(link,self.current+1) #next index insert
            self.current+=1 #updates current to the new spot
            while self.browserHistory.length() - 1 != self.current: #deletes any urls in front of current when doing a new navigate
                self.browserHistory.remove(self.browserHistory.length() - 1)
    
    def forward(self):
        if self.current >= self.browserHistory.length()-1:
            return #stays where it is when it cant move any more forward (at the end of the list)
        else:
            self.current+=1 #moves current up one spot
    
    
    def back(self): #basically the opposite of forward
        if self.current <0:
            return #stays where it is when it cant move any more backwards (at the front of the list)
        else:
            self.current-=1 #moves current down one spot
    
    def history(self):
        print()
        title="Oldest"
        print(title.center(30,"=")) #title print yipee
        for line in range(self.browserHistory.length()):
            if line==self.current: #cycles thru all the lines
                print(f"{self.browserHistory.get_entry(line)} ←----Current!")  #when it finds the current line it prints that
            else:
                print(self.browserHistory.get_entry(line))
        title="Newest"
        print(title.center(30,"=")) #title print pt.2 yipee
        print()