'''
Author: Lucia Ulate
KUID: 3173287
Date: 4/17/25
Lab: 7
Last modified: 4/17/25
Purpose: binary node class :)
'''

class BinaryNode:
    def __init__(self, entry):
        self.entry = entry
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.entry)