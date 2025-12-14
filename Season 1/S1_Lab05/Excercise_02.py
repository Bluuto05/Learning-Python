'''
Author: Lucia Ulate
KUID: 3173287
Date: 10/09/24
Lab: # 5
Last modified: 10/23/24
Purpose: Numerical File Analysis
Instructions:
    Obtain a file name from the user, which will contain data pertaining to a 2D grid of numbers
    Store the information from the file in a list of lists of floats
    Create a file for each of the following:
       - averages.txt : contains the overall average of the entire array, then the average of each row
       - reverse.txt : contains the original values but each row is reversed
       - flipped.txt : contains the original values but is flipped top to bottom (first row is now the last row etc.)
       - diagonal.txt: contains the array mirrored on the diagonal (if it is symmetric/NXN)
'''
#VSCode is silly so all this does is tell the terminal to look at the VSCode files for the files in the code (i think?)
import os
os.chdir(os.path.dirname(__file__))

filelist= []

print("Hi! The file name is 'Numbers.txt' :)")
file_name= input('File Name: ')

#reads the number file, strips, splits and add all the numbers to a list AS FLOATS!! so they're manipulateable.
ufile=open(file_name,"r")
for line in ufile:
    stripped=line.strip()
    split=stripped.split(" ") #splits the numbers on each line of the file into individual str
    
    for ustring in split:
        num=float(ustring)
        filelist.append(num)

ufile.close() 

#AVERAGES! uses the numbers in filelist and gives an average as a new .txt file     ||WORKS!!||
averages=open("Averages.txt","w")
tsum=0
for num in filelist:
    tsum+=num
averages.write(str(tsum/16)) #avg of entire file
averages.write("\n")

lavg1=((filelist[0]+filelist[1]+filelist[2]+filelist[3])/4)
averages.write(str(lavg1)) #avg of line 1
averages.write("\n")

lavg2=((filelist[4]+filelist[5]+filelist[6]+filelist[7])/4)
averages.write(str(lavg2)) #avg of line 2
averages.write("\n")

lavg3=((filelist[8]+filelist[9]+filelist[10]+filelist[11])/4)
averages.write(str(lavg3)) #avg of line 3
averages.write("\n")

lavg4=((filelist[12]+filelist[13]+filelist[14]+filelist[15])/4)
averages.write(str(lavg4)) #avg of line 4
averages.write("\n")
averages.close() #closes averages

#REVERSED! uses the numbers in filelist and returns them in a reverse order.     
revlist_i=0
reverse=open("Reverse.txt", "w")

while revlist_i<=3:
    reverse.write(f'{str(filelist[3-revlist_i])}  ')
    revlist_i+=1
reverse.write("\n")

while revlist_i<=7 and revlist_i>=3:
    reverse.write(f'{str(filelist[11-revlist_i])}  ')
    revlist_i+=1
reverse.write("\n")

while revlist_i<=11 and revlist_i>=7:
    reverse.write(f'{str(filelist[19-revlist_i])}  ')
    revlist_i+=1
reverse.write("\n")

while revlist_i<=15 and revlist_i>=11:
    reverse.write(f'{str(filelist[27-revlist_i])}  ')
    revlist_i+=1
reverse.write("\n")
reverse.close() #closes reverse

#Flipped! uses the numbers in filelist and returns them as the first row is now the last row, etc.   ||WORKS!!||
fliplist_i=0
flipped=open("Flipped.txt", "w")

while fliplist_i<=3:
    flipped.write(f'{str(filelist[(len(filelist)-1)-fliplist_i])}  ')
    fliplist_i+=1
flipped.write("\n")
while fliplist_i<=7:
    flipped.write(f'{str(filelist[15-fliplist_i])}  ')
    fliplist_i+=1
flipped.write("\n")
while fliplist_i<=11:
    flipped.write(f'{str(filelist[15-fliplist_i])}  ')
    fliplist_i+=1
flipped.write("\n")  
while fliplist_i<=15:
    flipped.write(f'{str(filelist[15-fliplist_i])}  ')
    fliplist_i+=1
flipped.write("\n")
flipped.close() #closes flipped       

#diagonal! flips it on a diagonal.  ||WORKS!!||
intlist=[]
intlist.append([filelist[0],filelist[1],filelist[2],filelist[3]])
intlist.append([filelist[4],filelist[5],filelist[6],filelist[7]]) 
intlist.append([filelist[8],filelist[9],filelist[10],filelist[11]])
intlist.append([filelist[12],filelist[13],filelist[14],filelist[15]])

diagonal=open("Diagonal.txt", "w")      
               
def diagon(matrix):
    for i in range(len(intlist)):
        for j in range (i+1,len(intlist)):
            intlist[i][j], intlist[j][i] = intlist[j][i], intlist[i][j]
    return matrix
dfinal=diagon(intlist)

for row in dfinal:
    diagonal.write(str(row))
    diagonal.write("\n")

#transpose!
transpose=open("Transpose.txt", "w")  
             
for row in dfinal:
    transpose.write(str(row))
    transpose.write("\n")

transpose.close() #finally jc

