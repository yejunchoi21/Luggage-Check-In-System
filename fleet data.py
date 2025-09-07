"""ENG 1P13: Integrated Cornerstone Design Projects in Engineering
Design Studio Project 1
Group: Thurs-38"""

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