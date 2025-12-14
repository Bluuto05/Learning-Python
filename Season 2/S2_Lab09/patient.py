'''
Author: Lucia Ulate
KUID: 3173287
Date: 5/01/25
Lab: 9
Last modified: 5/01/25
Purpose: patient class
'''

class Patient:
    def __init__(self, first, last, age, illness, severity, arrival):
        self.first = first
        self.last = last
        self.age = age
        self.illness = illness
        self.severity = severity
        self.arrvial = arrival

    def __str__(self):#for the print
        return f'Name: {self.first} {self.last}\n\t Age: {self.age}\n\t Suffers from: {self.illness}\n\t Illness severtiy: {self.severity}\n\t Arrival Order: {self.arrvial}'

    def __repr__(self): #for other goofier prints
        return f'Name: {self.first} {self.last}\n\t Age: {self.age}\n\t Suffers from: {self.illness}\n\t Illness severtiy: {self.severity}\n\t Arrival Order: {self.arrvial}'

    def __gt__(self, other):
        return self.severity > other.severity

    def __eq__ (self, other):
        return self.severity == other.severity

    def __lt__(self, other):
        if self.severity == other.severity:
            if self.age == other.age:
                return self.arrvial < other.arrival
            return self.age < other.age
        return self.severity < other.severity

    def __ne__(self, other):
        return self.severity != other.severity