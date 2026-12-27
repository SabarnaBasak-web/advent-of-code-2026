from math import isqrt

def getCharacter(seed,p):
    while p>=len(seed):
        k = p - len(seed)

        n = (isqrt(8 * k + 1) + 1) // 2
        blockStart = len(seed) + n * (n - 1) // 2
        offset = p - blockStart

        p = 2 * n - 2 - offset

    return seed[p] 




with open('./input.txt','r') as f:
    lines = f.read().splitlines()

seed = lines[0].split(": ")[1]
pwdStart = int(lines[1].split(": ")[1]) 
pwdLength = int(lines[2].split(": ")[1])


pwdStart+= 100000000000000
res = []

for i in range(pwdStart - 1, pwdStart + pwdLength - 1):
    res.append(getCharacter(seed, i))

print(''.join(res))



