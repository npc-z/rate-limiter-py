import sys
from collections import defaultdict

now = 0
counters = defaultdict(lambda: {"count": 0, "window": 0})
out = []

for raw in sys.stdin:
    line = raw.rstrip("\n")
    if not line: continue
    parts = line.split()
    cmd = parts[0]
    if cmd == "NOW":
        now = int(parts[1])
    elif cmd == "REQUEST":
        c = parts[1]
        window = (now // 60) * 60
        st = counters[c]
        # TODO: reset st's count if the window changed. If count >= 5,
        # append f"LIMITED retry_after=<seconds until next window>".
        # Otherwise increment count and append f"OK {5 - count}".
        pass
    elif cmd == "STATS":
        c = parts[1]
        out.append(f"count={counters[c]['count']} window={counters[c]['window']}")

print("\n".join(out))
