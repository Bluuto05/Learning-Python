'''
Author: Lucia Ulate
KUID: 3173287
Date: 09/25/24
Lab: # 3
Last modified: 09/25/24
Purpose: Program that finds sequences in a str. (Case Sensitive!)
'''
userstr = input("Enter a string:")
seq = input("Enter the sequence you want to count:")

casesen = input("Do you want it to be a Case-Sensitive match?:")

if casesen == "y" or casesen == "Y":
    print("In the string", "'"+userstr+"'", "the sequence", seq, "occurs", userstr.count(seq), "time(s)")
else:
    seql= int(seq.count('seq.lower'))
    seqc = int(seq.count('seq.capitalize'))
    print("In the string", "'"+userstr+"'", "the sequence", "'"+seq+"'", "occurs", (userstr.count(seq.lower()))+(userstr.count(seq.upper())), "time(s)")