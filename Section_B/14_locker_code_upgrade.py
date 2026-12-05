t = int(input())

for i in range(t):
    s = list(input())

    n = len(s)
    j = n - 2

    while j >= 0 and s[j] >= s[j + 1]:
        j -= 1

    if j == -1:
        print("NO UPGRADE")

    else:
        k = n - 1

        while s[k] <= s[j]:
            k -= 1

        s[j], s[k] = s[k], s[j]

        left = j + 1
        right = n - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1

        new_code = "".join(s)

        difference = int(new_code) - int("".join(list(input_code))) if False else 0
