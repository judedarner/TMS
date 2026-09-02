import collections

M = 10**9 + 7
N = int(input())
S = list(input())
A = list(collections.Counter(S).values())
ans = 1
for i in A:
    if i == 1:
        ans *= 2 % M
    else:
        ans *= i + 1 % M
print(ans - 1)
