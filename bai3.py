N = int((input()))
M = int((input()))
vuon = {
}

for i in range(0,N):
    vuon[i] = {}
    for j in range(0,N):
        vuon[i][j] = 0
do = 0
xanh = 0
xam = 0

for a in range(0,M):
    mau = list(map(int, input().split()))
    ht = mau[0]
    ct = mau[1]
    hd = mau[2]
    cd = mau[3]
    color = mau[4]
    soh = hd - ht + 1
    soc = cd - ct + 1
    for b in range(ct,cd+1):
        for c in range(ht,hd+1):
            if (vuon[c][b] == 0):
                vuon[c][b] = color
                if (color == 1):
                    do += 1
                if (color == 2):
                    xanh += 1
                if (color == 3):
                    xam += 1
            if (vuon[c][b] == 1):
                if (color == 2):
                    xam += 1
                    do = do - 1
                if (color == 3):
                    xam += 1
            if (vuon[c][b] == 2):
                if (color == 1):
                    xam += 1
                    xanh = xanh - 1
                if (color == 3):
                    xam += 1
print("do la ",do)
print("xanh la ",xanh)
print("xam la ",xam)
                    


    