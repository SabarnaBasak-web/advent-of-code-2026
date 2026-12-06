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
            for a in range(row):
                for b in range(1,col):
                    if r+a+b>=row or c+b>=col or c-a<0:
                        continue

                    if mat[r][c]=='#' and mat[r+a][c+b]=='#' and mat[r+a+b][c+b-a]=='#' and mat[r+b][c-a]=='#':
                        sqCount += 1

    print(sqCount)