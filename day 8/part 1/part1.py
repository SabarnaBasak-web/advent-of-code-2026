with open('./input.txt','r') as f:
    lines = f.read().splitlines()

seed = lines[0].split(": ")[1]
pwdStart = int(lines[1].split(": ")[1]) 
pwdLength = int(lines[2].split(": ")[1])


newStr = seed 
window = 1
for i in range(0,pwdStart+1):
    subStr = newStr[i:i+window][::-1]
    newStr = newStr + subStr
    window+=1



res = newStr[pwdStart-1:pwdStart+pwdLength-1]
print(res)





