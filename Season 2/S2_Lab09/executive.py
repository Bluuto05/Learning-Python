'''
Author: Lucia Ulate
KUID: 3173287
Date: 5/01/25
Lab: 9
Last modified: 5/01/25
Purpose: executive, reads the file, and picks out the commands to hand over to heap/patient classes
'''

from heapClass import MaxHeap
from patient import Patient

class Executive:
    def __init__(self, filename):
        self.filename=filename
        self.patientlist = []
        self.patient_heap = MaxHeap()
        self.fileread()

    def fileread(self):
            arrival= 0
            file=open(self.filename,"r")
            self.file_list=file.readlines()   #makes a list of each line/command in the file
            for line in self.file_list:
                if 'ARRIVE' in line:
                    line = line.strip()
                    info=line.split(' ')
                    arrival += 1
                    new = Patient(info[1], info[2], int(info[3]), info[4], int(info[5]), arrival)
                    self.patient_heap.add(new)

                elif 'COUNT' in line:
                        patients = self.patient_heap.heap_length()
                        if patients > 1:
                            print(f'There are {patients} patients waiting.') #multiple
                        if patients == 1:
                            print(f'There is {patients} patient waiting.') #singular
                        elif patients == 0:
                            print(f'There are no patients waiting.') #none
                elif 'NEXT' in line:
                    if self.patient_heap.heap_length() == 0: #if empty
                        print('No patients left.')
                    else:
                        print('Next patient: ')
                        print(f'\t{self.patient_heap.peek()}') #peek

                elif 'TREAT' in line: #treated=removed
                    self.patient_heap.remove()

                else: #some other command
                    print('Unknown command.')