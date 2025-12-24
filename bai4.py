N = int((input()))
M = int((input()))
bn = 10000000000000
ln = 0
tam = 0
ds = list(map(int, input().split()))
for i in range(0,N-M+1):
    for j in range(i,i+M):
        tam += ds[j]
    if tam <bn:
        bn = tam
    if tam >ln:
        ln = tam
    tam = 0

tam = ln - bn
print(tam)