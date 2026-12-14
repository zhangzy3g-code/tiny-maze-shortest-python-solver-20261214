import os
import sys
from collections import deque
for rows in os.listdir('/input'):
    sys.stdout = open('/output/' + rows[:-2] + 'out', 'w')
    sys.stdin = open('/input/' + rows)
    for start in range(int(input())):
        rows, file = map(int, input().split())
        rows = '#'.join(input() for start in range(rows)) + '#' * (file + 1)
        dist = [-1] * len(rows)
        start = rows.find("E")
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in (node + 1, node - file - 1, node - 1, node + file + 1):
                if rows[nxt] != '#' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find("S")])