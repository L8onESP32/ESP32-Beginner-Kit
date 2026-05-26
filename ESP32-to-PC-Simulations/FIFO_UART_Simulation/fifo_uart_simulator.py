#!/usr/bin/env python3
import os, sys, time, signal

# Create FIFOs if they don't exist
for fifo in ['/tmp/fifo_esp2pc', '/tmp/fifo_pc2esp']:
    if not os.path.exists(fifo):
        os.mkfifo(fifo)

def signal_handler(sig, frame):
    print("\nSimulator stopped. Press Enter to close...")
    input()
    sys.exit(0)
signal.signal(signal.SIGINT, signal_handler)

READ_FIFO = '/tmp/fifo_esp2pc'
WRITE_FIFO = '/tmp/fifo_pc2esp'

try:
    read_fd = os.open(READ_FIFO, os.O_RDONLY | os.O_NONBLOCK)
    write_fd = os.open(WRITE_FIFO, os.O_WRONLY)
    print(f"FIFO UART simulator reading {READ_FIFO}, writing {WRITE_FIFO}")
    print("Ready. Ctrl+C to stop.\n")
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)

buf = ""
while True:
    try:
        data = os.read(read_fd, 1024).decode('utf-8', errors='ignore')
    except BlockingIOError:
        time.sleep(0.01)
        continue
    if data:
        buf += data
        while '\n' in buf:
            line, buf = buf.split('\n', 1)
            line = line.strip()
            if not line:
                continue
            print(f"ESP32: {line}")
            if "sim echo:" in line.lower():
                print("(ignored)\n")
            else:
                reply = f"SIM echo: {line}\n"
                os.write(write_fd, reply.encode())
                print(f"Reply: {reply.strip()}\n")
    time.sleep(0.01)
