"""ENG 1P13: Integrated Cornerstone Design Projects in Engineering
Design Studio Project 1
Group: Thurs-38
Author: IIfeyinwa Mbielu
MacID: mbielui"""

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

def oversold (passenger_data,fleet_data,daily_data):
    """This function uses the outputs of passenger_data, fleet_data and daily_data as inputs. 
    the output is the number of oversold seats for business class and economy in two different lists""" 
    
    economic_oversold=[]
    business_oversold=[]
    
    for daily in daily_data:
        gate = daily[0]
        business_passengers = int(daily[1])
        economy_passengers = int(daily[2])

        # Find the corresponding plane model and its seat capacities
        plane_model = None
        business_capacity = 0
        economy_capacity = 0

        for fleet in fleet_data:
            
            if fleet[4] == gate and daily[0]:  # Match gate to find the correct plane
                plane_model = fleet[0]
                business_capacity = int(fleet[1])
                economy_capacity = int(fleet[2])
               
                # Calculate oversold seats ensuring no negatives
                if business_capacity < business_passengers:
                    boversold =  business_passengers - business_capacity
                else:
                    boversold = 0
                if economy_capacity<economy_passengers:
                    eoversold =  economy_passengers - economy_capacity
                else:
                    eoversold = 0
    
                business_oversold.append([plane_model, boversold])
                economic_oversold.append([plane_model, eoversold])

    return  business_oversold,economic_oversold

#Daily data - Sara Reyes
def daily_data(passenger_data):
    """Function that processes passenger data and sorts the number of seats per seat type
    and returns a 2D list with each gate's information"""
    
    #creates list for each gate and main list for all gates
    gates = "H-17","H-12","D-11","B-15","D-7","E-4","F-5"       #ordered this way to match fleet data order and rest of functions
    daily_data = [[gate, 0, 0] for gate in gates]

    for row in passenger_data:
        gate = row[2]
        seat_type = row[4]
        
        #compares passenger_data with daily_data sublist
        for gate_info in daily_data:
            if gate_info[0] == gate:
                if seat_type == "B":
                    gate_info[1] += 1
                elif seat_type == "E":
                    gate_info[2] += 1

    return daily_data