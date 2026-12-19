# Exercise 2: Network packet display

## What it does
The program lists network interfaces, lets the user select one, and displays metadata for 100 packets observed on that interface. Each displayed record includes source/destination addresses, protocol, TCP/UDP ports when present, and packet size.

Only metadata is displayed; packet payloads are not printed or saved. Capture only on systems and networks you are authorized to inspect.

## Requirements
- Python 3.10 or newer
- Scapy: install with the command below
- Npcap on Windows, or libpcap and suitable capture permissions on Linux/macOS

## Install and run
Run these commands from the repository root:

```bash
python -m pip install -r src/requirements.txt
python src/network_packets.py
```

The program lists available interfaces. Enter the number of the desired interface; enter 0 to exit. It then waits until 100 packets have been observed and prints each packet's metadata.

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_exercise_02.py' -v
```

Packet visibility depends on the operating system, driver, permissions, and interface traffic. ICMP has no port numbers; TCP and UDP port numbers are displayed when available.
