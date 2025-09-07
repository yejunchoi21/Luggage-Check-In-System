"""ENG 1P13: Integrated Cornerstone Design Projects in Engineering
Design Studio Project 1
Group: Thurs-38
Author: Gaurinanda Abhilash
MacID: abhilasg"""

#Passenger data function
def passenger_data():
    """Function opens passanger text file and makes it into a 2D list of said data"""
    file = open("passenger_data_v2.txt")
    passenger= []
    for line in file:
        line = line.strip()
        line = line.split(",") # turn each line into a list of plane details
    
        passenger.append(line)

    file.close()
    return(passenger)

#Fleet data function
def fleet_data():
    """Function opens fleet text file and makes it into a 2D list of said data"""
    file = open("fleet_data.txt")
    fleetdata= []
    for line in file:
        line = line.strip()
        line = line.split(",")
    
        fleetdata.append(line)

    file.close()
    return(fleetdata)
        
def overweight(fleet_data,passenger_data):
    """Function that takes output from passenger_data and fleet_data to produce two 2D list that
    sorts number of overweight bags per plane and exceeding weight per passenger"""
    passenger_overweight = []
    passenger_details = []
    
    for plane in fleet_data:
        # scan the fleet data file to get the info of plane
        plane_model = plane[0] 
        gate = plane[4]
        destination = plane[5]
        max_weight = int(plane[7])
        
        num_overweight = 0
        for passenger in passenger_data:
            # scan the passenger data file to get the info of passenger
            first_name = passenger[0] 
            last_name = passenger[1]
            passenger_gate = passenger[2]
            passenger_destination = passenger[3]
            passenger_weight = float(passenger[6])

            
            if passenger_gate == gate and passenger_destination == destination: # match up passenger to plane
                
                if passenger_weight > max_weight: 
                    num_overweight += 1
                    weight_exceeded = round(passenger_weight-max_weight,1) 
                    passenger_details.append([first_name,last_name,passenger_gate,weight_exceeded]) # add info to the second 2D list
                
        passenger_overweight.append([plane_model,num_overweight]) # add info to the first 2D list
                
    return passenger_details,passenger_overweight

                    
                    
            
        
        
