#!/usr/bin/env python3
import serial, glob, signal, sys, threading, time, os

# Create FIFOs if they don't exist
for fifo in ['/tmp/fifo_esp2pc', '/tmp/fifo_pc2esp']:
    if not os.path.exists(fifo):
        os.mkfifo(fifo)

def signal_handler(sig, frame):
    print("\nForwarder stopping...")
    sys.exit(0)
signal.signal(signal.SIGINT, signal_handler)

ports = glob.glob('/dev/ttyUSB*') + glob.glob('/dev/ttyACM*')
if not ports:
    print("No ESP32 found")
    sys.exit(1)
port = ports[0]
print(f"Using {port}")

ser = serial.Serial(port, 115200, timeout=0.1)
fifo_out = open('/tmp/fifo_esp2pc', 'wb')
fifo_in = open('/tmp/fifo_pc2esp', 'rb')

def esp_to_fifo():
    while True:
        data = ser.read(1024)
        if data:
            fifo_out.write(data)
            fifo_out.flush()
        time.sleep(0.01)

def fifo_to_esp():
    while True:
        try:
            data = fifo_in.read(1024)
            if data:
                ser.write(data)
        except BlockingIOError:
            time.sleep(0.01)

thread1 = threading.Thread(target=esp_to_fifo)
thread2 = threading.Thread(target=fifo_to_esp)
thread1.daemon = True
thread2.daemon = True
thread1.start()
thread2.start()

print("FIFO UART forwarder ready. Press Ctrl+C to stop.\n")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nStopping...")
    sys.exit(0)
