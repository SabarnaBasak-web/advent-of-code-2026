def applyOperation(startingValue, operation:str)->int:

    if operation.isdigit():
        return startingValue*10 + int(operation)

    elif '*' in operation:
        return startingValue * int(operation[1:])

    elif '/' in operation:
        return startingValue // int(operation[1:])

    elif '->' in operation:
        old,new = operation.split('->')
        if old in str(startingValue):
            return int(str(startingValue).replace(old,new))
        else:
            return startingValue

    elif operation == 'oct':
        return int(oct(startingValue)[2:])

    elif operation == 'bksp':
        return startingValue // 10


    return 0 

with open('./input.txt','r') as f:
    lines = f.read().split()

    buttons = [lines[1:-1] for lines in lines]
    print(buttons)


    startingSet=set([0])
    visitedSet=[]
    unvisitedSet = [0]
    for i in range(1,4):
        for i in range(len(unvisitedSet)):
            for button in buttons:
                result = applyOperation(unvisitedSet[0], button)

                if result not in unvisitedSet and result not in visitedSet:
                    unvisitedSet.append(result)
                    startingSet.add(result)

            visitedSet.append(unvisitedSet.pop(0))

            print(f"Visited: {visitedSet}, Unvisited: {unvisitedSet}, StartingSet: {startingSet}")

    sum = 0
    for value in startingSet:
        sum += value
    print(f"Sum: {sum}")

