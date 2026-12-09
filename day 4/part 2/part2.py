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

    combined_line = "".join(lines)
    # first check the string which doesn't have any ? 
    result = getCombinedMinPattern(combined_line)
    print(result)
    