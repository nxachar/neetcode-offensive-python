import sys
import os

if len(sys.argv) != 3:
    print("usage python3 top_talker.py passwordfile k enter full paths")
    sys.exit(1)

logf = sys.argv[1]
k = int(sys.argv[2])

def top_k(logf, k):
    with open(logf, 'r') as f:
        logs = f.read().splitlines()

        count = {}

        for log in logs:
            count[log] = count.get(log, 0) + 1

        ranked = sorted(count, key = count.get, reverse = True)

        top_talkers = ranked[:k]

        total = len(logs)

        print(f"total connections = {total}")

        print(f"unique destinations = {len(ranked)}")

        for ip in top_talkers:
          print(f"top {k} connections = {ip} → {count[ip]}")

result = top_k(logf, k)
