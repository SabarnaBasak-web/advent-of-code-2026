
from collections import defaultdict, deque

def bfs(graph,start):
    queue = deque([start])
    distance = {start:0}

    while queue:
        currNode = queue.popleft()

        for n in graph[currNode]:
            if n not in distance:
                distance[n] = distance[currNode] + 1
                queue.append(n)

    return distance 

graph = defaultdict(list)

with open('./input.txt', 'r') as f:
    for line in f.read().splitlines():
        
        source,neighbor = line.split('-')
        source = int(source)
        neighbor = map(int,neighbor.split(','))

        for n in neighbor:

            graph[source].append(n)
            graph[n].append(source)

    corners = [node for node in graph if len(graph[node]) == 2]
    distA = bfs(graph, corners[0])
    distB = bfs(graph, corners[1])
    distC = bfs(graph, corners[2])
    distD = bfs(graph, corners[3])

    for node in graph:
        if distA[node] == distB[node] == distC[node] == distD[node]:
            print(node)
            break


