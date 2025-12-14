'''
Author: Lucia Ulate
KUID: 3173287
Date: 09/18/24
Lab: lab # 2
Last modified: 09/18/24
Purpose: Soda Packer Program (Excluding if statements & loops)
'''


usodas=int(input("How many sodas do you have?  "))
ufridge = (usodas/24)
print("Fridge Cubes:", int(ufridge))
usodas= (usodas%24)
upack = (usodas/6)
print("Six Packs:", int(upack))
usodas=(usodas%6)
print("Singles:", usodas)