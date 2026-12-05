s = input()

unique = len(set(s))

count = {}
left = 0
formed = 0

min_length = len(s) + 1
start = 0

for right in range(len(s)):
    ch = s[right]

    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1

    if count[ch] == 1:
        formed += 1

    while formed == unique:
        length = right - left + 1

        if length < min_length:
            min_length = length
            start = left

        left_ch = s[left]
        count[left_ch] -= 1

        if count[left_ch] == 0:
            formed -= 1

        left += 1

print(min_length, start + 1)
print(s[start:start + min_length])
