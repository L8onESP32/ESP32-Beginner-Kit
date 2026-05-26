FIFO‑Based Simulation – Two terminals, more flexible

    Uses two named pipes: /tmp/fifo_esp2pc (ESP32 → PC) and /tmp/fifo_pc2esp (PC → ESP32).

    Forwarder (fifo_uart_forwarder.py): reads ESP32 serial (using threads) and writes to fifo_esp2pc; also reads from fifo_pc2esp and writes to ESP32.

    Simulator (fifo_uart_simulator.py): reads from fifo_esp2pc, processes lines (echoes with SIM echo:), and writes replies to fifo_pc2esp. Testet with EESP32 Dev Module to Simulation project.
