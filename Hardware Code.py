#Hardware Code

#Linear actuator
#--------------------------------------------------------------------------------
import sys
import time
sys.path.append('../')
from Common.standalone_actuator_lib import *
from Common.barcode_checker import *
bot = qbot()
scanner = barcode_checker()
#--------------------------------------------------------------------------------
# RUN THIS SCRIPT TO CONTROL THE ACTUATORS.
#--------------------------------------------------------------------------------
# STUDENT CODE BEGINS
#---------------------------------------------------------------------------------
bot.activate_linear_actuator
time.sleep(15)
bot.linear_actuator_out(time_extend)
time.sleep(360)
bot.linear_actuator_in(time_extend)

#---------------------------------------------------------------------------------
# STUDENT CODE ENDS
#---------------------------------------------------------------------------------

#Q-Arm Code
#--------------------------------------------------------------------------------
import sys
sys.path.append('../')
from Common.hardware_project_library import *
from Common.barcode_checker import *
from Common.standalone_actuator_lib import *

hardware = True
arm = qarm(project_identifier, ip_address, hardware)
table = servo_table(ip_address, None, hardware)
bot = qbot()
scanner = barcode_checker()
#--------------------------------------------------------------------------------
# STUDENT CODE BEGINS
#---------------------------------------------------------------------------------

import time
suitcase_amt = 4

arm.home()
table.stop()

def pick_up():
    arm.home()
    arm.rotate_base(-90)
    time.sleep(2)
    arm.rotate_shoulder(-5)
    time.sleep(2)
    arm.rotate_elbow(35)
    time.sleep(2)
    arm.rotate_shoulder(12)
    time.sleep(2)
    arm.control_gripper(45)
    time.sleep(2)
    arm.rotate_elbow(-45)
    time.sleep(2)
    
for suitcase in range(suitcase_amt):
    if scanner.barcode_check() == "Platform":
        table.rotate_table_angle(180)
        pick_up()
        time.sleep(2)
        arm.rotate_base(75)
        time.sleep(2)
        arm.rotate_shoulder(-5)
        time.sleep(2)
        arm.control_gripper(-45)
        
    else:
        table.rotate_table_angle(180)
        pick_up()
        time.sleep(2)
        arm.rotate_base(90)
        time.sleep(2)
        arm.rotate_base(90)
        time.sleep(2)
        arm.rotate_shoulder(20)
        time.sleep(2)
        arm.rotate_elbow(15)
        time.sleep(2)
        arm.control_gripper(-45)
        
arm.home()

#---------------------------------------------------------------------------------
# STUDENT CODE ENDS
#---------------------------------------------------------------------------------