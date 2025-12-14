from node import Node

class LinkedQueue():
    def __init__(self):
        self._front=None
        self._back=None

    def is_empty(self):
        if self._front is None and self._back is None:
            return True
        else:
            return False 

    def enqueue(self,entry): 
        if self.is_empty() is True:
            self._front=Node(entry)
            self._back=self._front
        else:
            new=Node(entry)
            self._back.next=new
            self._back=new
        return

    def dequeue(self):
            if self.is_empty():
                raise RuntimeError
            elif self._front is self._back:
                temp=self.front.entry
                self._front=None
                self._back=None
            else:
                temp=self._front.entry
                self._front=self._front.next
                return temp

    def peek_front(self):
        if self.is_empty():
            raise RuntimeError
        else:
            return self._front.entry