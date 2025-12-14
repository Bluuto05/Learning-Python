'''
Author: Lucia Ulate
KUID: 3173287
Date: 03/28/25
Lab: # 5
Last modified: 04/03/25
Purpose: executive class! preps everything to run from the driver class (file reading, actual running of the browser class etc) '''

from browser import webBrowser

class Executive:
    def __init__(self, filename):
        self.filename=filename
        self.fileread()
        self.run()
    def fileread(self):
        try:
            file=open(self.filename,"r")
            self.file_list=file.readlines()   #makes a list of each line/command in the file
        except:
            raise RuntimeError("Invalid File Name :<") #error catch for no file found

    def run(self): #will take the file_list and read each file for the command, then hand it off to web browser
        da_web=webBrowser() #fire name i know :)
        for command in self.file_list: #sorts through each line/command
            if "NAVIGATE" in command: #if NAVIGATE, take the url name and hand it to browser's navigate_to
                command=command.strip()
                link=command.replace("NAVIGATE ","")
                #print(link)  #test for what's being sent as a link name to navigate
                da_web.navigate_to(link)
            if "BACK" in command: #hands it to browser's back method
                da_web.back()
            if "FORWARD" in command: #hands it to browser's forward method
                da_web.forward()
            if "HISTORY" in command: #hands it to browser's history method
                da_web.history()
                