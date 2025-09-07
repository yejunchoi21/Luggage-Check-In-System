# -*- coding: utf-8 -*-
"""
Created on Thu Nov 28 15:42:38 2024

@author: Fates
"""

def passenger_data():
    file = open("passenger_data_v2.txt")
    passenger= []
    for line in file:
        line = line.strip() # remove trailing space
        line = line.split(",") # turn each line into a list of plane details
    
        passenger.append(line) # append each flight info as a list into final list

    file.close()
    return(passenger)


def fleet_data():
    file = open("fleet_data.txt")
    fleetdata= []
    for line in file:
        line = line.strip() # remove trailing space
        line = line.split(",") # turn each line into a list of plane details
    
        fleetdata.append(line) # append each flight info as a list into final list

    file.close()
    return(fleetdata)

def time_delay(passenger_data, fleet_data):
    result = []
    for plane in fleet_data:
        model = plane[0]
        gate = plane[4]
        num_late_layer = 0
        #we have to add up the number of passengers with late arrival status and a layover
        for passenger in passenger_data:
            #gate represnts the specific gate. If its a different gate, ex gate == H-17, it'll run
            if passenger[2] == gate:
                #if late is present in the list and or layover is present, a number
                if len(passenger) == 8 and passenger[5] == "Late" and passenger[7] == "Layover":
                    num_late_layer += 1
        result.append([model, num_late_layer])
    return result

fleet = fleet_data()
passenger = passenger_data()

print(time_delay(passenger,fleet))