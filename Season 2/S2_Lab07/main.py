'''
Author: Lucia Ulate
KUID: 3173287
Date: 4/17/25
Lab: 7
Last modified: 4/17/25
Purpose: user menu/main for the binary search tree
'''
from bst import BinarySearchTree
def print_menu():
        print("\nWelcome to BST!\nPlease select an option:\n1) Add\n2) Print\n3) Exit :3")

def unum():
    good=False
    while good==False:
            u_input=int(input("Enter your choice: "))
            print()
            if u_input<1 or u_input>3:
                print("Please enter a valid option.")
            else:
                return u_input
            
def visit_function(node_entry): #does the visit for the order traversals
    return node_entry            

def main():
    print()
    tree=BinarySearchTree()
    print_menu()
    uNum=unum()
    while uNum!=3: #this jsut loops the menu until they pick 3 to exit
        if uNum==1:
            u_entry = input("Enter the values of your BST as a comma separated list: ")
            u_entry = u_entry.split(",")
            add_list = []
            for entry in u_entry:
                    val = int(entry.strip())
                    if val not in add_list:
                        add_list.append(val)
            for entry in add_list:
                tree.add(entry)
            print_menu()
            uNum=unum()

        elif uNum==2:
            if tree.is_empty()==True:
                print("The tree is empty. Please add to your tree before printing!")
            else:
                order=input("Enter traversal Order (Pre, In, Post):")
                if order=="pre" or order=="Pre" or order=="PRE":
                    tree.preorder(visit_function) #preorder traversal
                elif order=="in" or order=="In" or order=="IN":
                    tree.inorder(visit_function)
                elif order=="post" or order=="Post" or order=="POST":
                    tree.postorder(visit_function)
                else:
                    print("Please try again.")
            print_menu()
            uNum=unum()
    print()
    print("Goodbye! :3") #exits


main()
