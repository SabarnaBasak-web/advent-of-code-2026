from collections import defaultdict, deque
from math import isqrt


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

def getCoordinates(graph,known,target):
    corners = [node for node in graph if len(graph[node])==2]

    distances = {}

    for corner in corners:
        distances[corner] = bfs(graph,corner)

    size = isqrt(len(graph))
    d = size -1 

    for A in corners:
        for B in corners:
            if A == B:
                continue 

            if  distances[A][B] != d:
                continue
            
            # A and B are adjacent corners 
            coordinates = {}

            for node in graph:
                distA = distances[A][node]
                distB = distances[B][node]

                r = (distA + distB - d) // 2
                c = (distA - distB + d) // 2

                coordinates[node] = (r,c)

            firstNode =  next(iter(known))

            x,y = known[firstNode]
            r,c = coordinates[firstNode]

            offsetX = x - c 
            offsetY = y - r

            isValid = True 

            for node,(x,y) in known.items():
                r,c = coordinates[node]

                if (c + offsetX,r + offsetY) != (x,y):
                    isValid = False 
                    break

            if isValid:
                r,c = coordinates[target]
                return ( c + offsetX, r + offsetY)



graph = defaultdict(set)

with open('./input.txt', 'r') as f:
    for line in f.read().splitlines():
        
        source,neighbor = line.split('-')
        source = int(source)
        neighbor = map(int,neighbor.split(','))

        for n in neighbor:

            graph[source].add(n)
            graph[n].add(source)


    known = {
    1: (47,30),
    2: (29,59),
    3: (56,35)
    }

    target = 2026

    res = getCoordinates(graph,known,target)
    print(res)
