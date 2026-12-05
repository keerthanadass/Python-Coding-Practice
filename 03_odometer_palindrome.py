t = int(input())

for i in range(t):
    num = int(input())

    for j in range(1, 1000001):
        next_num = (num + j) % 1000000

        s = str(next_num).zfill(6)

        left = 0
        right = 5
        palindrome = True

        while left < right:
            if s[left] != s[right]:
                palindrome = False
                break

            left += 1
            right -= 1

        if palindrome:
            print(s, j)
            break
