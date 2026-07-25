import pycomm3
import csv
import os
import time
import datetime

from pycomm3 import LogixDriver

# Define the PLC IP address
plc = LogixDriver('192.168.1.60')
# Open connection to PLC
PLC_connectionresult = False
PLC_connectionresult = plc.open()

# Print connection status
if PLC_connectionresult==True:
    print("PLC connected succesfully")
elif PLC_connectionresult==False:
    print("PLC did not connect")

# Specify the filename
filename = 'PartData_230611.csv'

# Check if file exists
file_exists = os.path.isfile(filename)

# Define Header for spreadsheet
header = [
    'Build String', 'Build Date', 'Build Time', 'Cycle Result', 'Screw 1 Result', 'Screw 1 Torque', 'Screw 1 Angle', 'Screw 2 Result', 'Screw 2 Torque', 'Screw 2 Angle', 
    'Screw 3 Result', 'Screw 3 Torque', 'Screw 3 Angle', 'Screw 4 Result', 'Screw 4 Torque', 'Screw 4 Angle', 'Screw 5 Result', 'Screw 5 Torque', 'Screw 5 Angle',
    'Screw 6 Result', 'Screw 6 Torque', 'Screw 6 Angle', 'Screw 7 Result', 'Screw 7 Torque', 'Screw 7 Angle', 'Screw 8 Result', 'Screw 8 Torque', 'Screw 8 Angle',
    'Screw 9 Result', 'Screw 9 Torque', 'Screw 9 Angle', 'Screw 10 Result', 'Screw 10 Torque', 'Screw 10 Angle', 'Screw 11 Result', 'Screw 11 Torque', 'Screw 11 Angle',
    'Screw 12 Result', 'Screw 12 Torque', 'Screw 12 Angle'
]

# Write headers to CSV file if it doesn't exist
with open(filename, 'a', newline='') as file:
    writer = csv.writer(file)
            
    if not file_exists:
        writer.writerow(header)

# Initialize Trigger Acknowledge in PLC to false
TriggerAckResult = plc.write('Python_TriggerAck', False)
if TriggerAckResult.value==False:
    print("Trigger Acknowledge initialized successfully")
else:
    print("Error initializing Trigger Acknowledge")

currentsecond = time.localtime(time.time())

# Main loop
while True:
    
    currentheartbeat = plc.read('Python_Heartbeat')
    time.sleep(1)
    print(currentsecond)
    print(currentheartbeat)
    nt = time.localtime(time.time())
    if nt.tm_sec != currentsecond.tm_sec:
        if currentheartbeat.value == True:
            plc.write('Python_Heartbeat', False)
            currentsecond = time.localtime(time.time())
        elif currentheartbeat.value == False:
            plc.write('Python_Heartbeat', True)
            currentsecond = time.localtime(time.time())


    if plc.read('Python_Trigger').value:
        tag1 = plc.read('InsideBuildString')
        tag2 = plc.read('DateString')
        tag3 = plc.read('TimeString')
        tag4 = plc.read('Python.CycleResult')
        tag5 = plc.read('Python.Screw[1].Result')
        tag6 = plc.read('Python.Screw[1].Torque')
        tag7 = plc.read('Python.Screw[1].Angle')
        tag8 = plc.read('Python.Screw[2].Result')
        tag9 = plc.read('Python.Screw[2].Torque')
        tag10 = plc.read('Python.Screw[2].Angle')
        tag11 = plc.read('Python.Screw[3].Result')
        tag12 = plc.read('Python.Screw[3].Torque')
        tag13 = plc.read('Python.Screw[3].Angle')    
        tag14 = plc.read('Python.Screw[4].Result')
        tag15 = plc.read('Python.Screw[4].Torque')
        tag16 = plc.read('Python.Screw[4].Angle')
        tag17 = plc.read('Python.Screw[5].Result')
        tag18 = plc.read('Python.Screw[5].Torque')
        tag19 = plc.read('Python.Screw[5].Angle')
        tag20 = plc.read('Python.Screw[6].Result')
        tag21 = plc.read('Python.Screw[6].Torque')
        tag22 = plc.read('Python.Screw[6].Angle')
        tag23 = plc.read('Python.Screw[7].Result')
        tag24 = plc.read('Python.Screw[7].Torque')
        tag25 = plc.read('Python.Screw[7].Angle')
        tag26 = plc.read('Python.Screw[8].Result')
        tag27 = plc.read('Python.Screw[8].Torque')
        tag28 = plc.read('Python.Screw[8].Angle')
        tag29 = plc.read('Python.Screw[9].Result')
        tag30 = plc.read('Python.Screw[9].Torque')
        tag31 = plc.read('Python.Screw[9].Angle')
        tag32 = plc.read('Python.Screw[10].Result')
        tag33 = plc.read('Python.Screw[10].Torque')
        tag34 = plc.read('Python.Screw[10].Angle')     
        tag35 = plc.read('Python.Screw[11].Result')
        tag36 = plc.read('Python.Screw[11].Torque')
        tag37 = plc.read('Python.Screw[11].Angle')
        tag38 = plc.read('Python.Screw[12].Result')
        tag39 = plc.read('Python.Screw[12].Torque')
        tag40 = plc.read('Python.Screw[12].Angle')        

        BuildString = str(tag1.value)
        DateAsString = str(tag2.value)
        TimeAsString = str(tag3.value)
        CycleResult = str(tag4.value)
        Screw1Result = str(tag5.value)
        Screw1Torque = str(tag6.value)
        Screw1Angle = str(tag7.value)
        Screw2Result = str(tag8.value)
        Screw2Torque = str(tag9.value)
        Screw2Angle = str(tag10.value)
        Screw3Result = str(tag11.value)
        Screw3Torque = str(tag12.value)
        Screw3Angle = str(tag13.value)
        Screw4Result = str(tag14.value)
        Screw4Torque = str(tag15.value)
        Screw4Angle = str(tag16.value)
        Screw5Result = str(tag17.value)
        Screw5Torque = str(tag18.value)
        Screw5Angle = str(tag19.value)
        Screw6Result = str(tag20.value)
        Screw6Torque = str(tag21.value)
        Screw6Angle = str(tag22.value)
        Screw7Result = str(tag23.value)
        Screw7Torque = str(tag24.value)
        Screw7Angle = str(tag25.value)
        Screw8Result = str(tag26.value)
        Screw8Torque = str(tag27.value)
        Screw8Angle = str(tag28.value)
        Screw9Result = str(tag29.value)
        Screw9Torque = str(tag30.value)
        Screw9Angle = str(tag31.value)
        Screw10Result = str(tag32.value)
        Screw10Torque = str(tag33.value)
        Screw10Angle = str(tag34.value)
        Screw11Result = str(tag35.value)
        Screw11Torque = str(tag36.value)
        Screw11Angle = str(tag37.value)
        Screw12Result = str(tag38.value)
        Screw12Torque = str(tag39.value)
        Screw12Angle = str(tag40.value)

        data = [
    [BuildString, DateAsString, TimeAsString, CycleResult, Screw1Result, Screw1Torque, Screw1Angle, Screw2Result, Screw2Torque, Screw2Angle, 
     Screw3Result, Screw3Torque, Screw3Angle, Screw4Result, Screw4Torque, Screw4Angle, Screw5Result, Screw5Torque, Screw5Angle,
     Screw6Result, Screw6Torque, Screw6Angle, Screw7Result, Screw7Torque, Screw7Angle, Screw8Result, Screw8Torque, Screw8Angle,
     Screw9Result, Screw9Torque, Screw9Angle, Screw10Result, Screw10Torque, Screw10Angle, Screw11Result, Screw11Torque, Screw11Angle,
     Screw12Result, Screw12Torque, Screw12Angle]
]

        # Write data to a CSV file
        with open(filename, 'a', newline='') as file:
            writer = csv.writer(file)            
            writer.writerows(data)

        plc.write('Python_TriggerAck', True)
        while plc.read('Python_Trigger').value:
            time.sleep(0.1)
        plc.write('Python_TriggerAck', False)
