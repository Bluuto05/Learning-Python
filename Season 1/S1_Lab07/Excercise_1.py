'''
Author: Lucia Ulate
KUID: 3173287
Date: 11/10/24
Lab: # 7
Last modified: 11/10/24
Purpose: Reads a file inputted by the user and returns a file with the word count and another file with unique words.
'''

#cleans words
def clean_word(words):
    cleaned_words=[]
    words=words.replace(";"," ")
    words=words.replace(","," ")
    words=words.replace("."," ")
    words=words.split()
    for w in words:
        w=w.lower()
        w=w.strip(" ")
        w=w.strip("'[(;:.,!?)]'")
        w=w.rstrip(",")
        w=w.strip(":")
        w=w.strip(".")
        w=w.strip("-")
        w=w.strip('"')
        cleaned_words.append(w)
    return(cleaned_words)

#builds a dict with word count of every "cleaned" word
def build_count(text):
    count_dict= {}
    text=clean_word(text)
    for text_word in text:
        if text_word in count_dict:
                count_dict[text_word] += 1
        else:
            count_dict[text_word] = 1
    return (count_dict)

def unique_words(user_dict):
    unique_list=[]
    for key,value in user_dict.items():
        if value == 1:
            unique_list.append(key)
    return (unique_list)

#add outputs to file, make sure main() works!
    
def main():
    message="Welcome to the Word Counter!"
    print(message.center(20,"="))
    u_file_name=input("Enter a file name:    ")
    u_file=open(u_file_name,"r")
    u_text=u_file.read()
    
    u_dict=build_count(u_text) #builds the wordcount dict with the user file
    
#writes the user dict to a wordcount file
    word_txt=open('word_count.txt','w')
    word_txt.write('|\tWord\t|\tCount\t|\n')
    for key, value in u_dict.items():
        word_txt.write(f'{key}\t\t{value}\t\n')
    word_txt.close() 
    

#writes the user dict's unique words to a uniqueWords file
    unique_txt=open('unique_words.txt','w')
    unique_txt.write('Words That Appear Only Once:\n')
    for items in unique_words(u_dict):
        unique_txt.write(f'{items}\n')
    unique_txt.close()    
    u_file.close()
    
    print ("")
    print(f"The file '{u_file_name}' has been processed!")
    print(f"Output stored in 'word_count.txt' & 'unique_words.txt'.")
    print("")
    print("Exiting...:3")
    print(" ")
    exit()

main()


