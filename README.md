# Software Engineering Laboratory — Exercises

This repository contains the six programming exercises. All six programs are implemented to run in a terminal, as required by the assignment. Python 3.10+ is used; only the network-packet exercise needs Scapy.

## Exercises

| # | Exercise | Source code | Run command | README |
|---|---|---|---|---|
| 1 | Array processing | [src/array_processing.py](src/array_processing.py) | `python src/array_processing.py` | [README](exercises/exercise-01-array-processing/README.md) |
| 2 | Network packet display | [src/network_packets.py](src/network_packets.py) | `python src/network_packets.py` | [README](exercises/exercise-02-network-packets/README.md) |
| 3 | Terminal Snake | [src/snake.py](src/snake.py) | `python src/snake.py` | [README](exercises/exercise-03-snake-terminal/README.md) |
| 4 | Password checker/generator | [src/password_tool.py](src/password_tool.py) | `python src/password_tool.py` | [README](exercises/exercise-04-password-tool/README.md) |
| 5 | Number guessing game | [src/number_guessing.py](src/number_guessing.py) | `python src/number_guessing.py` | [README](exercises/exercise-05-number-guessing/README.md) |
| 6 | Parking fee calculator | [src/parking.py](src/parking.py) | `python src/parking.py` | [README](exercises/exercise-06-parking/README.md) |

## Install the network exercise dependency

From the repository root:

```bash
python -m pip install -r src/requirements.txt
```

Packet capture may require Npcap on Windows, libpcap on Linux/macOS, and appropriate operating-system permissions. Use the packet viewer only on systems and networks you are authorized to inspect.

## Run all automated tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The parking program currently rounds down to complete hours for hourly charges; the teacher's instructions do not define how to round a partial hour. All program records are kept in memory during the run.
