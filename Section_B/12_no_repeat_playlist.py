n = int(input())
songs = input().split()

seen = {}
left = 0
max_length = 0
start = 0

for right in range(n):
    song = songs[right].lower()

    if song in seen and seen[song] >= left:
        left = seen[song] + 1

    seen[song] = right

    length = right - left + 1

    if length > max_length:
        max_length = length
        start = left

print(max_length)

for i in range(start, start + max_length):
    print(songs[i], end=" ")
