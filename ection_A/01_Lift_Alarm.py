capacity = int(input())
n = int(input())
weights = list(map(int, input().split()))

total = 0
inside = 0
for i in range(n):
    if total + weights[i] <= capacity:
        total += weights[i]
        inside += 1
    else:
        break
if inside == n:
    print("ALL IN", total)
else:
    waiting = n - inside
    print(inside, total, "WAITING", waiting)
