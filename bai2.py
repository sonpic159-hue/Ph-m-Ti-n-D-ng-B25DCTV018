N = int((input()))
M = int((input()))
datuoi = 0
vuon = {
}

for i in range(0,N):
    vuon[i] = {}
    for j in range(0,N):
        vuon[i][j] = 0

for a in range(0,M):
    maytuoi = list(map(int, input().split()))
    x = maytuoi[0]
    y = maytuoi[1]
    nc = maytuoi[2]
    for b in range(-nc,nc+1):
        if (x + b >= 0) and (x + b <= N - 1):
            if (vuon[x + b][y] == 0):
                vuon[x + b][y] = 1
                datuoi += 1
    for c in range(-nc,nc+1):
        if (y + c >= 0) and (y + c <= N - 1):
            if (vuon[x][y + c] == 0):
                vuon[x][y + c] = 1
                datuoi += 1
s = N*N - datuoi
print(s)






