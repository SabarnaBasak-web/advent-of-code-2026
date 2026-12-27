import numpy as np 
import re 


with open('./input.txt','r') as f:
    lines = f.read().splitlines()


location = set() 
for line in lines:
    location.update(re.findall(r'\b[A-Z]+\b',line))


locationIndex = {
    name: i for i, name in enumerate(sorted(location))
}

A = np.zeros((len(lines), len(location)))
B = np.zeros((len(lines), 2))

for i, line in enumerate(lines):

    if ' is at ' in line:
        source, coord = line.split(' is at ')
        x, y = map(int, coord.split(','))

        A[i][locationIndex[source]] = 1
        B[i] = [x, y]

    elif ' from ' in line:
        newCoord, fromCoord = line.split(' from ')
        source, coord = newCoord.split(' is ')
        x, y = map(int, coord.split(','))

        A[i][locationIndex[source]] += 1
        A[i][locationIndex[fromCoord]] -= 1
        B[i] = [x, y]

    elif ' is between ' in line:
        source, betweenSource = line.split(' is between ')
        org1, org2 = betweenSource.split(' and ')

        A[i][locationIndex[source]] += 2
        A[i][locationIndex[org1]] -= 1
        A[i][locationIndex[org2]] -= 1
        B[i] = [0, 0]

# Step 5: Solve the simultaneous equations
solution, residuals, rank, singularValues = np.linalg.lstsq(
    A, B, rcond=None
)

# Step 6: Extract coordinates of X
x, y = solution[locationIndex['X']]

print(f"{round(x)},{round(y)}")

