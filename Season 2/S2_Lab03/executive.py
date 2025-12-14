from cpu_scheduler import scheduler
from process import Process
from function import Function

import os
os.chdir(os.path.dirname(__file__)) #VSCode is silly so all this does is tell the terminal to look at the right files, and not crashout

class Executive():
        def __init__(self,filename): #takes in a line
            self.filename=filename
            try:
                self.readfile=open(filename,"r")
                self.readfile=self.readfile.readlines()   #makes a list of each line in the file called READFILE!
                
            except:
                raise RuntimeError("Invalid File Name :3") #error catch for no file found
            self.run(self.readfile)
                
        def run(self,readfilelist):
            cpuQ=scheduler()
            for line in readfilelist:
                if "START" in line:
                    line=line.replace("START","")
                    line=line.replace("\n","")
                    line=line.replace(' ',"")
                    cpuQ.START_process(line)
                elif "CALL" in line:
                    line=line.replace("CALL","")
                    line=line.replace("\n","")
                    if "yes" in line:
                        line=line.replace("yes","")
                        func_obj=Function(line,"yes")
                        cpuQ.CALL_process(func_obj)
                    else:
                        line=line.replace("no","")
                        func_obj=Function(line, "no")
                        cpuQ.CALL_process(func_obj)

                elif "RETURN" in line: 
                    cpuQ.RETURN_process() 

                elif "RAISE" in line:
                    cpuQ.RAISE_process()
