n = int(input())
arr = list(map(int, input().split()))

total = sum(arr)

if total % n != 0:
    print(-1)

else:
    avg = total // n

    balance = 0
    moves = 0

    for i in range(n - 1):
        balance += arr[i] - avg
        moves += abs(balance)

    print(moves)
