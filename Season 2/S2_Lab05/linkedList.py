'''
Author: Lucia Ulate
KUID: 3173287
Date: 03/28/25
Lab: # 5
Last modified: 04/03/25
Purpose: linked list class for a bigger program '''

from node import Node

class LinkedList:
    def __init__(self):
        self._front=None
        self._length=0

    def jumper(self,index): #jumper function to find nodes at a certain index
        if index==0:
            jumper=self._front
            return jumper #catch in case index is 0 and it still uses jumper, otherwise it would error out for the range (-1) later on
        else:
            jumper=self._front
            for _ in range (index): #cycles through nodes until it finds the 
                    jumper=jumper.next
            return jumper


    def length(self): #self-explanatory, h
        return self._length 

    def is_empty(self): #self-explanatory, helpful sometimes tho
        return self._front is None


    def insert(self,entry,index): 
            new=Node(entry)
            if  index <0 or index > self._length: #index error catch
                raise RuntimeError("Invalid Index")
            elif index ==0: #if adding at the first/front of the queue
                new.next=self._front
                self._front=new
                self._length+=1
            elif index>0: #any other normal insert
                jumped=self.jumper(index-1)
                temp=jumped.next
                jumped.next=new
                new.next=temp
                self._length+=1

    def remove(self,index): 
        if index >=self._length or index <0: #index error catch
            raise IndexError
        elif index==0: #removing from the front
            pop=self._front
            self._front=self._front.next
            self._length-=1
            return pop.entry #returns popped entry
        else:   #removing from anywhere else
            jumped=self.jumper(index-1) #place finder
            pop=jumped.next
            jumped.next=pop.next
            self._length-=1
            return pop.entry #returns popped entry

    def get_entry(self,index):
        if  index <0 or index > self.length(): #index error catch
            raise IndexError
        elif index==0:  #finding from the front
            return self._front.entry
        else: #finding from anywhere else
            get=self.jumper(index).entry  #place's entry finder
            if get is None:
                raise IndexError(f"{index} is out of index")  #index error catch thing just in case
            return get

    def set_entry(self, index, entry): 
        if  index <0 or index > self.length:    #index error catch
            raise RuntimeError("Non Existent Index")
        elif index==0:                  #setting from the front
            og_entry=self._front.entry
            self._front.entry=entry
            return og_entry  #returns the replaced entry
        else:   #setting from anywhere else
            jumped=self.jumper(index) #place's entry finder
            og_entry=jumped.entry
            jumped.entry=entry
            return og_entry #returns the replaced entry

    def clear(self): #self explanatory
        self._front=None
        self._length=0