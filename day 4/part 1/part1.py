def getMinPattern(line):

    for k in range(1, len(line)+1):
        isValid = True
        for i in range(len(line)):
            if line[i] != line[i%k]:                
                isValid=False
                break
            
        if isValid:
            return k            

    return 0

def getCombinedMinPattern(line):
    if all(c == '?' for c in line):
        return 1

    else:
        for k in range(1, len(line)+1):
            minSubStr= ['?']*k
            isValid = True
            for i in range(len(line)):
                if line[i]!='?':
                    if minSubStr[i%k] == '?':
                        minSubStr[i%k] = line[i]
                    elif minSubStr[i%k] != line[i]:
                        isValid=False
                        break

            if isValid:
                return  k
        return 0

with open('./input.txt', 'r') as f:
    lines = f.read().splitlines()

    # first check the string which doesn't have any ? 
    print(lines)
    count = 0
    for line in lines:
        if "?" not in line:
            count+= getMinPattern(line)

        else:
            count += getCombinedMinPattern(line)
    print(count)