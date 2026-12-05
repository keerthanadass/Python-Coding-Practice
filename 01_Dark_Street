s = input()
count = 0
max_count = 0
start = 0
max_start = 0

for i in range(len(s)):
    if s[i] == '0':
        if count == 0:
            start = i + 1

        count += 1

        if count > max_count:
            max_count = count
            max_start = start
    else:
        count = 0

if max_count == 0:
    print("ALL LIT")
else:
    print(max_count, max_start)
