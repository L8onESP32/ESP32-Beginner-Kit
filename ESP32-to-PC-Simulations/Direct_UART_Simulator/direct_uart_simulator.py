#!/usr/bin/env python3
"""
Direct UART simulator – reads from ESP32, echoes back, avoids loops.
"""
import serial, glob, time

ports = glob.glob('/dev/ttyUSB*') + glob.glob('/dev/ttyACM*')
if not ports:
    print("No ESP32 found")
    exit(1)
port = ports[0]
print(f"Using {port}")
ser = serial.Serial(port, 115200, timeout=1)
print("Direct UART simulator ready. Press Ctrl+C to stop.\n")

while True:
    line = ser.readline()
    if line:
        text = line.decode('utf-8', errors='replace').strip()
        if not text:
            continue
        print(f"ESP32: {text}")
        if "sim echo:" in text.lower():
            print("(ignored)\n")
        else:
            reply = f"SIM echo: {text}\n"
            ser.write(reply.encode())
            print(f"Reply: {reply.strip()}\n")
    time.sleep(0.001)
