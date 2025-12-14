'''
Author: Lucia Ulate
KUID: 3173287
Date: 10/06/24
Lab: # 4
Last modified: 10/06/24
Purpose: Captain's Log (Logs Planets until the end of a mission, can then indicate a planet's neighbors)
'''

log = []
mission = False

while mission == False:
    planet=input("Enter planet name:   ")
    log.append(planet.lower())
    status=input("Is the mission over? (Y/N):   ")
    if status=="y" or status=="Y":
        mission = True 

if mission== True:
    planet_search=(input("What planet's neighbors do you want to find?: "))
    planet_base=log.index(planet_search.lower())
    neigh_1= log[planet_base-1]
    neigh_2=log[planet_base+1]
    print(neigh_1.capitalize())
    print(neigh_2.capitalize())
    print("")
    print("Bye Bye :3")
            

          
