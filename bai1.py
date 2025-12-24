N = int((input()))
M = int((input()))


ds = list(map(int, input().split()))
s = 0


ds.sort()

for j in range(M,N,M):
        s = s + ds[j]
print(s)
