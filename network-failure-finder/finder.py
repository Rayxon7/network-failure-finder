# Network Failure Finder
# Reads a small network and answers two questions:
#   1. If one device fails, which devices lose the internet?
#   2. What is the path from a device to the internet?
from collections import deque
import sys

ROOT = "internet"


def load_network(path):
    """Return a dictionary: device -> list of devices that depend on it."""
    children = {}
    with open(path) as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "->" in line:
                device, parent = [part.strip() for part in line.split("->")]
            else:
                device, parent = line, None
            children.setdefault(device, [])
            if parent is not None:
                children.setdefault(parent, []).append(device)
    return children


def reachable(children, failed=None):
    """BFS from the internet. A failed device blocks everything behind it."""
    seen = {ROOT}
    queue = deque([ROOT])
    while queue:
        current = queue.popleft()
        for child in children.get(current, []):
            if child != failed and child not in seen:
                seen.add(child)
                queue.append(child)
    return seen


def lost_devices(children, failed):
    """Devices that were online before the failure but not after it."""
    before = reachable(children)
    after = reachable(children, failed)
    return sorted(before - after - {failed})


def path_to_internet(children, device):
    """BFS that remembers each device's parent, then walks back."""
    parent = {ROOT: None}
    queue = deque([ROOT])
    while queue:
        current = queue.popleft()
        for child in children.get(current, []):
            if child not in parent:
                parent[child] = current
                queue.append(child)
    if device not in parent:
        return None
    path = []
    while device is not None:
        path.append(device)
        device = parent[device]
    return path


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "network.txt"
    children = load_network(path)
    devices = sorted(d for d in children if d != ROOT)
    print("Devices:", ", ".join(devices))
    name = input("Which device failed? ").strip()
    if name not in children or name == ROOT:
        print("Unknown device.")
        return
    lost = lost_devices(children, name)
    print(f"If {name} fails, {len(lost)} device(s) lose the internet:")
    for device in lost:
        print("  -", device, "| normal path:", " -> ".join(path_to_internet(children, device)))


if __name__ == "__main__":
    main()
