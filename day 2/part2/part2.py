with open('./input.txt','r') as f:
    content = f.read()
    
    pattern = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
    sortedPattern = {'r':0,'v':0,'b':0,'g':0,'y':0,'o':0}
    sum=0
    currChar = 'r'

    # sorting in the order rvbgyo
    for char in content:
        if char in sortedPattern:
            sortedPattern[char]+=1
    sortedString = "".join(key*value for key,value in sortedPattern.items())
   
    for char in sortedString:
        curSum= (pattern[char] - pattern[currChar])%6

        if(curSum<=0):
            sum+= 6 + curSum
        else:
            sum+=curSum
        currChar = char

    print(sum)

    
