with open('./input.txt','r') as f:
    content = f.read()
    
    pattern = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
    sum=0
    currChar = 'r'
    for char in content:
        curSum= (pattern[char] - pattern[currChar])%6

        if(curSum<=0):
            sum+= 6 + curSum
        else:
            sum+=curSum
        currChar = char

    print(sum)

    
