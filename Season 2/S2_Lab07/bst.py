'''
Author: Lucia Ulate
KUID: 3173287
Date: 4/17/25
Lab: 7
Last modified: 4/17/25
Purpose: binary search tree class :)
'''
from binaryNode import BinaryNode

class BinarySearchTree:
        def __init__(self):
            self._root = None
        
        def is_empty(self):
            return self._root is None

        def add(self,entry):
            if self._root is None:
                self._root = BinaryNode(entry)
            else:
                return self._rec_add(entry, self._root)

        def _rec_add(self,entry, cur_node):
            if entry < cur_node.entry:
                if cur_node.left is None:
                    cur_node.left = BinaryNode(entry)
                else:
                    self._rec_add(entry, cur_node.left)
            elif entry > cur_node.entry:
                if cur_node.right is None:
                    cur_node.right = BinaryNode(entry)
                else:
                    self._rec_add(entry, cur_node.right)
            else:
                raise KeyError #duplicate killer

        def preorder(self, visit_function):
            self._rec_preorder(visit_function, self._root)

        def _rec_preorder(self, visit_function, cur_node): #visit, left, right
            if cur_node is None: #base case return
                return
            print(visit_function(cur_node.entry))  #does the visit by calling the visit func and print that visit function on
            self._rec_preorder(visit_function, cur_node.left) #left,
            self._rec_preorder(visit_function, cur_node.right)#right
            return 

        def inorder(self, visit_function):
                self._rec_inorder(visit_function, self._root)

        def _rec_inorder(self,visit_function, cur_node): #left, visit, right
            if cur_node is None: #base case return
                return
            self._rec_inorder(visit_function, cur_node.left) #left,
            print(visit_function(cur_node.entry)) #visit
            self._rec_inorder(visit_function, cur_node.right) #right
            return 
        
        def postorder(self, visit_function):
            self._rec_postorder(visit_function, self._root)

        def _rec_postorder(self, visit_function, cur_node): #left, right, visit  
            if cur_node is None:
                return
            self._rec_postorder(visit_function, cur_node.left) #left
            self._rec_postorder(visit_function, cur_node.right) #right
            print(visit_function(cur_node.entry)) #visit
            return 