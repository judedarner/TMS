from sys import stdin

input = stdin.readline

N = input().rstrip()
a = [int(x) for x in input().split()]
ans = 0
for val in a:
    if a.index(val) % 2 != 0 and val % 2 != 0:
        ans = ans + 1
print(ans)
