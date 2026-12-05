n, b = map(int, input().split())
arr = list(map(int, input().split()))

count = 0
longest = 0
total = 0

freq = {0: 1}
first = {0: 0}

for i in range(1, n + 1):
    total += arr[i - 1]

    needed = total - b

    if needed in freq:
        count += freq[needed]

        length = i - first[needed]

        if length > longest:
            longest = length

    if total in freq:
        freq[total] += 1
    else:
        freq[total] = 1
        first[total] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)
