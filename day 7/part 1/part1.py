
from collections import deque


coordinates = {}

with open('./input.txt', 'r')as f:
    lines = f.read().splitlines()

    print(lines)

conditions = deque([])
# options 
# 1. is at, 2. is coordinate from  3. is between 
for line in lines:
    conditions.append(line)


while conditions:

    prevLength = len(conditions)
    for _ in range(prevLength): 
        curr =  conditions.popleft()


        if ' is at ' in curr:
                source, coord = curr.split(' is at ')
                x, y = map(int, coord.split(','))
                coordinates[source] = (x, y)
        
        if ' from ' in curr:
            newCoor , fromCord = curr.split(' from ')
            # if from Coordinate exists in the dictionary 
            if fromCord in coordinates:
                x,y = coordinates[fromCord]

                source, coord = newCoor.split(' is ')
                x1,y1 = map(int, coord.split(','))
                newX = x + x1 
                newY = y + y1
                coordinates[source] = (newX, newY)

            # else part if doesn't exists in dictionary then 
            else:
                conditions.append(curr)

        if ' between ' in curr:
            source, betweenSource = curr.split(' is between ')
            org1,org2 = betweenSource.split(' and ')
         
            if org1 in coordinates and org2 in coordinates:
                
                x1,y1 = coordinates[org1]
                x2,y2 = coordinates[org2]

                newX = (x1+x2)//2
                newY = (y1+y2)//2
                coordinates[source] = (newX,newY)

            else:
                conditions.append(curr)

        if ' SHOVEL ' in coordinates:
            break 

    if len(conditions) == prevLength:
        break 

x,y = coordinates['SHOVEL']
print(x,y)
    
