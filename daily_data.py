"""ENG 1P13: Integrated Cornerstone Design Projects in Engineering
Design Studio Project 1
Group: Thurs-38
Author: Sara Reyes
MacID: reyesbas"""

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