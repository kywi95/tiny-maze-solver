import os
import re
import sys
from collections import Counter, defaultdict, deque
for name in os.listdir("/input"):
    for rows in re.split(r"\d+ \d+\n", open("/input/" + name).read())[1:]:
        s = rows.find("\n") + 1
        start = rows.find("E")
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + s, node - s, node - 1, node + 1:
                if nxt in range(len(rows)) and rows[nxt] > ")" and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find("S")], file=open("/output/" + name[:-2] + "out", "a"))