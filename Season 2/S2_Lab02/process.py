'''The imaginary function class!
does all the "start", "call", "return" and "raise" commands
'''
from function import Function
from stack import LinkedStack

class Process:
    def __init__(self,name):
        self._funcname=name
        self.callstack=LinkedStack()
        
        
    def Call(self,callname, exception=False):
        newcall=Function(callname,exception)
        self.callstack.push(newcall)
        
    def Return(self): 
            temp=self.callstack.pop()
            return temp

    def Raise(self):
            temp=self.callstack._top.entry
            if temp._exception == True:
                pop_val=self.callstack.pop()
                return True,pop_val
            elif  temp._exception != True:
                pop_val=self.callstack.pop()
                return False,pop_val
