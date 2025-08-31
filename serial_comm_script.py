import serial
import time
import random

ser = serial.Serial('COM6', 9600) 

time.sleep(2)

while True:
    number = random.randint(1, 5)
    print(f"Python sends: {number}")
    ser.write(f"{number}\n".encode())

    while ser.in_waiting == 0:
        pass 

    response = ser.readline().decode().strip()
    print(f"Arduino replied with: {response}")

    try:
        sleep_time = int(response)
        print(f"Python sleeping for {sleep_time} seconds...\n")
        time.sleep(sleep_time)
    except ValueError:
        print("Invalid response from Arduino.")