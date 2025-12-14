'''The imaginary function class!
does all the "start", "call", "return" and "raise" commands
'''
from function import Function
from stack import LinkedStack

class Process:
    def __init__(self,name):
        self.name=name
        self.callstack=LinkedStack()
        self.main()
        
        
    def main(self):
        self.callstack.push(Function('main'))
    
    def Call(self,callname,):
        self.callstack.push(callname.name)
        
    def Return(self): 
            temp=self.callstack.pop()
            return temp

    def Raise(self):
            if self.callstack.peek.exceptions=='yes':
                return True
            else:
                temp=self.callstack.pop
                return False and temp 


    def __str__(self):
        return f'{self.name}'
    def __repr__(self):
        return f'{self.name}'