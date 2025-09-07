"""ENG 1P13: Integrated Cornerstone Design Projects in Engineering
Design Studio Project 1
Group: Thurs-38"""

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




