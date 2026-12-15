import os
import re
from collections import deque
for name in os.listdir('/input'):
    for rows in re.split(r'\d+ \d+\n', open('/input/' + name).read())[1:]:
        width = rows.find('\n') + 1
        dist = [-1] * len(rows)
        start = rows.find('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + width, node - width, node - 1, node + 1:
                if nxt in range(len(rows)) and rows[nxt] > ')' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('S')], file=open('/output/' + name[:-2] + 'out', 'a'))
