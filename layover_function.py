"""ENG 1P13: Integrated Cornerstone Design Projects in Engineering
Design Studio Project 1
Group: Thurs-38
Author: Fares Banat
MacID: banatf"""

def layover(fleet_data, passenger_data):
    """Function that uses output from passenger_data and fleet data to produce two 2D lists
    in respect to passengers with layovers; one sorted by passenger, the second by plane"""
    
    # Initialize layover with plane models and counts
    layover = [
        ["Boeing 777-300ER", 0], 
        ["Boeing 777-200LR", 0], 
        ["Airbus A330-300", 0], 
        ["Embraer A330-300", 0], 
        ["Airbus A319-100", 0], 
        ["Boeing 737 MAX 8", 0], 
        ["Airbus A321-200", 0]
    ]
    
    layoverNames = [[] for _ in range(len(passenger_data))]

    for i in range(len(passenger_data)):
            if passenger_data[i][7] == "Layover":
                layoverNames[i].append(passenger_data[i][0])
                layoverNames[i].append(passenger_data[i][1])
                layoverNames[i].append(passenger_data[i][2])
                gate = passenger_data[i][2]

                if gate == "H-17":
                    layover[0][1] += 1
                elif gate == "H-12":
                    layover[1][1] += 1
                elif gate == "D-11":
                    layover[2][1] += 1
                elif gate == "B-15":
                    layover[3][1] += 1
                elif gate == "D-7":
                    layover[4][1] += 1
                elif gate == "E-4":
                    layover[5][1] += 1
                elif gate == "F-5":
                    layover[6][1] += 1

    layoverNames = [sublist for sublist in layoverNames if sublist]
    return layoverNames,layover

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

print(layover(fleet_data(), passenger_data()))