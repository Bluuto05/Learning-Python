from process import Process

#VSCode is silly so all this does is tell the terminal to look at the VSCode files for the files in the code
import os
os.chdir(os.path.dirname(__file__))

class Executive:
    def __init__(self,file):
        try:
            readfile=open(file,"r")
            readfile=readfile.readlines()   #makes a list of each line in the file
        except:
            raise RuntimeError("Invalid File Name :3") #error catch for no file found
        for line in readfile:
            if "START" in line:
                line=line.replace("START","")
                line=line.replace("\n","")
                self.function=Process(line) #does START
                self.function.callstack.push(line)
                print(f'{line} Process Started.')
            elif "CALL" in line:
                    line=line.replace("CALL","")
                    line=line.replace("\n","")
                    if "yes" in line:
                        line=line.replace("yes","")
                        self.function.Call(line,"yes") #does CALL if exception==yes
                        print(f'{self.function._funcname} calls{line}function.')
                    else:
                        line=line.replace("no","")
                        self.function.Call(line) #does CALL if exception==No
                        print(f'{self.function._funcname} calls{line}function')
            elif "RETURN" in line:
                    returned=self.function.Return() #does RETURN 
                    if self.function.callstack.is_empty(): #if the process is empty, ends the process
                        print(f'{self.function._funcname} has main return. {self.function._funcname} Process ended.')
                    else: #if the process is NOT empty, returns the top-most process in the stack
                        print(f'{self.function._funcname} has{returned.name}return') 
            elif "RAISE" in line: 
                    top=self.function.callstack._top.entry #finds the top's name
                    print(f'{self.function._funcname} has{top.name}raise an exception.') #says top handles exception
                    raising=self.function.Raise() #first raise, essentially pops the first func of the stack
                    loop=True #helps make the loop condition for the raising
                    while loop==True:
                        if raising[0]!=False:  #if IT CANNOT HANDLE AN EXCEPTION, says that and raises again (I'm not quite sure how/why this worked, but it does!!!!)
                            print(f'{self.function._funcname} pops{raising[1].name}off call stack for unhandled exception')
                            raising=self.function.Raise() #does the rest of the raises afterwars until the exception can be handled
                        elif raising[0]!=True:  #if IT CAN HANDLE AN EXCEPTION, 
                                print(f'{self.function._funcname} has{raising[1].name}handle the exception and continues running.') #says that,
                                repush=raising[1].name  
                                self.function.Call(repush,"yes")  #repushes the last node, (because it was popped off and idk how to make it not do that)
                                loop=False #and breaks the loop (I'm still not  sure how/why this worked but at this point I'm thankful it just does)


