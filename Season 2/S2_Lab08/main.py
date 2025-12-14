'''
Author: Lucia Ulate
KUID: 3173287
Date: 4/24/25
Lab: 8
Last modified: 4/24/25
Purpose: user menu/main for the pokemon binary search tree
'''
from bst import BinarySearchTree
from fileRead import FileRead
from pokemon import Pokemon

def print_menu(): #Self explanatory (SE)
        print("\n========================\n       POKEMONxBST\n========================\nPlease select an option:\n1) Add\n2) Search\n3) Print BST\n4) Remove\n5) Copy\n6) Exit :3\n========================")

def unum(): #usermenu input
    good=False
    while good==False:
            u_input=int(input("Enter your choice: "))
            print()
            if u_input<1 or u_input>6:
                print("Please enter a valid option.")
            else:
                return u_input
            
def visit_function(node_entry): #does the visit for the order traversals
    return node_entry            

def valid_id(): #SE
    good = False
    while good is False:
        try:
            id = int(input('Enter the pokedex number: '))
            if id <= 0:
                raise ValueError
            good = True
            return id
        except:
            print('Poke ID must be a positive integer')

def valid_copy(): #SE
    good = False
    while good is False:
        try:
            check = input('Use the copy or the og tree?: ')
            if check != 'copy' or check != 'og':
                if check == 'og' or check == 'copy':
                    good = True
                else:
                    raise ValueError
            return check
        except:
            print("Please enter 'og' or 'copy'")

def main():
    userfile=input("File Name: ")
    main_tree=FileRead(userfile)
    print_menu()
    uNum=unum()
    made_copy=False
    while uNum!=6: #this jsut loops the menu until they pick 6 to exit
        if uNum==1: #add
            if made_copy is True: # copy check
                use=valid_copy()
                if use=="og":
                    EN_name = input("Enter the EN Name: ")
                    JP_name = input("Enter the JP Name: ")
                    poke_id= valid_id()
                    new=Pokemon(EN_name, poke_id, JP_name) #makes the new pokemon object
                    if main_tree.poke_tree.search(new) is True:
                        print("This pokedex number already exists.")
                    else:
                        main_tree.poke_tree.add(new) #adds it to the main
                else: #using copy
                    EN_name = input("Enter the EN Name: ")
                    JP_name = input("Enter the JP Name: ")
                    poke_id= valid_id()
                    new=Pokemon(EN_name, poke_id, JP_name)
                    if copy_tree.poke_tree.search(new) is True:
                        print("This pokedex number already exists.")
                    else:
                        copy_tree.poke_tree.add(new) #adds it to the main
            else:  #exsts in the case users havent made a copy yet
                EN_name = input("Enter the EN Name: ")
                JP_name = input("Enter the JP Name: ")
                poke_id= valid_id()
                new=Pokemon(EN_name, poke_id, JP_name) #makes the new pokemon object
                if main_tree.poke_tree.search(new) is True:
                    print("This pokedex number already exists.")
                else:
                    main_tree.poke_tree.add(new) #adds it to the main
        #menu 1 reset
            print_menu() 
            uNum=unum()
        elif uNum==2:#search
            if made_copy is True:
                use = valid_copy()
                if use_copy == 'copy': #search copy
                    search_id = valid_id()
                    search_id_ob = Pokemon('unum', search_id, 'unum')#have to make a new object to search for id (comparing object w another object)
                    if  copy_tree.search(search_id_ob) is False:
                        print('Item not found')
                else:
                    search_id = valid_id() 
                    search_id_ob = Pokemon('unum', search_id, 'unum')
                    if  main_tree.poke_tree.search(search_id_ob) is False:
                        print('Item not found')
            else: #search when no copy exists
                search_id = valid_id()
                search_id_ob = Pokemon('unum', search_id, 'unum') 
                if  main_tree.poke_tree.search(search_id_ob) is False:
                    print('Item not found')

        #menu 2 reset
            print_menu() 
            uNum=unum()
        elif uNum==3:#print 
            if made_copy is True:
                    use = valid_copy()
                    if use == 'copy': #print copy
                        if copy_tree.is_empty():
                            print("The tree is empty. Please add to your tree before printing!")
                        else:
                            order=input("Enter traversal Order (Pre, In, Post):")
                            if order=="pre" or order=="Pre" or order=="PRE":
                                copy_tree.poke_tree.preorder(visit_function) #preorder traversal
                            elif order=="in" or order=="In" or order=="IN":
                                copy_tree.poke_tree.inorder(visit_function)
                            elif order=="post" or order=="Post" or order=="POST":
                                copy_tree.poke_tree.postorder(visit_function)
                            else:
                                print("Please try again.")

                    else:
                        if main_tree.poke_tree.is_empty()==True:
                            print("The tree is empty. Please add to your tree before printing!")
                        else:
                            order=input("Enter traversal Order (Pre, In, Post):")
                            if order=="pre" or order=="Pre" or order=="PRE":
                                main_tree.poke_tree.preorder(visit_function) #preorder traversal
                            elif order=="in" or order=="In" or order=="IN":
                                main_tree.poke_tree.inorder(visit_function)
                            elif order=="post" or order=="Post" or order=="POST":
                                main_tree.poke_tree.postorder(visit_function)
                            else:
                                print("Please try again.")

            else: #print when no copy exists
                if main_tree.poke_tree.is_empty()==True:
                    print("The tree is empty. Please add to your tree before printing!")
                else:
                    order=input("Enter traversal Order (Pre, In, Post):")
                    if order=="pre" or order=="Pre" or order=="PRE":
                        main_tree.poke_tree.preorder(visit_function) #preorder traversal
                    elif order=="in" or order=="In" or order=="IN":
                        main_tree.poke_tree.inorder(visit_function)
                    elif order=="post" or order=="Post" or order=="POST":
                        main_tree.poke_tree.postorder(visit_function)
                    else:
                        print("Please try again.")
            print_menu()
            uNum=unum()
        elif uNum==4:#remove
            if made_copy is True:
                use_copy = valid_copy()
                if use_copy == 'copy': #search copy
                    u_remove = valid_id()
                    user_pokeremove = Pokemon('removing', u_remove, 'removing')
                    copy_tree.remove(user_pokeremove)
                else:
                    u_remove = valid_id()
                    user_pokeremove = Pokemon('removing', u_remove, 'removing')
                    main_tree.poke_tree.remove(user_pokeremove)       
            else:
                u_remove = valid_id()
                user_pokeremove = Pokemon('removing', u_remove, 'removing')
                main_tree.poke_tree.remove(user_pokeremove)
            print_menu() 
            uNum=unum()
        elif uNum==5:#copy
            if made_copy is True:
                print('A copy has already been made.')
            else:
                copy_tree = BinarySearchTree().bst_copy(main_tree.poke_tree)
                made_copy = True
                print('Copy made.')
            print_menu()
            uNum=unum()

    print()
    print("Goodbye! :3") #exits
    print()


main()
