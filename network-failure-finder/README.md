# Network Failure Finder

When one device in a network fails, every device behind it loses the internet. This small Python program finds those devices.

## What it does
- Reads a network from `network.txt` (each line says which device a device depends on)
- Asks which device failed
- Lists every device that loses the internet and shows its normal path

## Example
```
Which device failed? switch_b
If switch_b fails, 3 device(s) lose the internet:
  - laptop_1 | normal path: laptop_1 -> switch_b -> router_main -> internet
  - laptop_2 | normal path: laptop_2 -> switch_b -> router_main -> internet
  - printer | normal path: printer -> switch_b -> router_main -> internet
```

## Algorithms and data structures
| Part | Used for |
|---|---|
| Dictionary (adjacency list) | Stores which devices depend on each device |
| Breadth-first search (BFS) with a queue | Finds every device that can still reach the internet |
| Set difference | Devices online before the failure but not after it |
| Parent dictionary | Rebuilds the path from a device back to the internet |

BFS visits each device and connection once, so the time is O(V + E).

## Run
```
python finder.py
python -m unittest
```
