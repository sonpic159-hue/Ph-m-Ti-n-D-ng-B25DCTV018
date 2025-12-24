

vuon = {
}
cot = 0
hang = 0
ln = 0
bn = 10000000000000

for i in range(0,5):
    vuon[i] = {}
    oke= list(map(int, input().split()))
    for j in range(0,5):
        vuon[i][j] = oke[j]
for x in range(0,5):
    for y in range(0,5):
        cot += vuon[x][y]
    cot = int(cot/5)
    if (cot < bn):
        bn = cot
    if (cot > ln):
        ln = cot
    cot = 0
for y in range(0,5):
    for x in range(0,5):
        hang += vuon[x][y]
    hang = int(hang/5)
    if (hang < bn):
        bn = hang  
    if (hang > ln):
        ln = hang
    hang = 0
cheo1 = int((vuon[1][1] + vuon[2][2] + vuon[3][3] + vuon[4][4] + vuon[0][0])/5)
cheo2 = int((vuon[0][4] + vuon[1][3] + vuon[2][2] + vuon[3][1] + vuon[4][0])/5)
if (cheo1 < bn):
    bn = cheo1
if (cheo1 > ln):
    ln = cheo1
if (cheo2 < bn):
    bn = cheo2
if (cheo2 > ln):
    ln = cheo2
kq = ln + bn
print(kq)

