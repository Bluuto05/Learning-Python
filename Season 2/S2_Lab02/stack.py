'''THE Stack CLASS!
-Makes stacks, and handles all is_empty, push, pop & peek :)
'''

from node import Node

class LinkedStack:
    def __init__(self):
        self._top=None
        
    def is_empty(self):
        return self._top is None
    
    def push(self,entry):
        temp=Node(entry)
        temp.next=self._top
        self._top=temp
        
    def pop(self):
        if not self.is_empty():
            temp=self._top
            self._top=self._top.next
            return temp.entry
        else:
            raise RuntimeError("Stack is Empty")
        
    def peek(self):
        if not self.is_empty():
            return self._top.entry
        else:
            raise RuntimeError("Stack is Empty")
