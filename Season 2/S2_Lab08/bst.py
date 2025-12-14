'''
Author: Lucia Ulate
KUID: 3173287
Date: 4/24/25
Lab: 8
Last modified: 4/24/25
Purpose: binary node and binary search tree class :)
'''

class BinaryNode:
    def __init__(self, entry):
        self.entry = entry
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.entry)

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

        
        def search(self,target):
                return self._rec_search(target,self._root)

        def _rec_search(self,target, cur_node):  
            if cur_node is None:
                return False
            elif cur_node.entry == target:
                print(f'{cur_node.entry}')
                return True
            else:#search LST and RST
                is_in_LST = self._rec_search(target, cur_node.left)
                is_in_RST = self._rec_search(target, cur_node.right)
                return is_in_LST or is_in_RST

        def node_copy(self,node):
            if node is None:
                return None
            new = BinaryNode(node.entry)
            new.left = self.node_copy(node.left)
            new.right = self.node_copy(node.right)
            return new

        def bst_copy(self, original_tree):
            new = BinarySearchTree()
            new._root = self.node_copy(original_tree._root)
            return new

        def remove(self, entry):
            return self._rec_remove(entry, self._root)
    
        def _rec_remove(self, entry, cur_node):
            if cur_node is None:
                return None

            if entry < cur_node.entry:
                cur_node.left = self._rec_remove(entry, cur_node.left)
            elif entry > cur_node.entry:
                cur_node.right = self._rec_remove(entry, cur_node.right)
            else:
                # Node found
                if cur_node.left is None:
                    return cur_node.right
                elif cur_node.right is None:
                    return cur_node.left

                # Two children: find max in left subtree
                max_node = self._find_max(cur_node.left)
                cur_node.entry = max_node.entry
                cur_node.left = self._rec_remove(max_node.entry, cur_node.left)

            return cur_node

        def _find_max(self, node):
            current = node
            while current.right is not None:
                current = current.right
            return current