with open('./input.txt', 'r') as f:
    lines = f.read()

    mat:list[list[str]]=[]

    for line in lines.splitlines():
        mat.append(list(line))

    row = len(mat)
    col = len(mat[0])

    sqCount = 0

    for r in range(row):
        for c in range(col):
            for d in range(1, min(row-r, col-c)):
                
                if mat[r][c] =="#" and mat[r+d][c] =="#" and mat[r][c+d] =="#" and mat[r+d][c+d] =="#":
                    sqCount += 1

    print(sqCount)