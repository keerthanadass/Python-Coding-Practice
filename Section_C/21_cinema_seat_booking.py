r, s = map(int, input().split())
n = int(input())

seats = []

for i in range(r):
    seats.append(["."] * s)

for i in range(n):
    command = input().split()

    if command[0] == "BOOK":
        row = ord(command[1]) - ord('A')
        start = int(command[2]) - 1
        count = int(command[3])

        if start + count > s:
            print("FAILED")

        else:
            free = True

            for j in range(start, start + count):
                if seats[row][j] == "X":
                    free = False
                    break

            if free:
                for j in range(start, start + count):
                    seats[row][j] = "X"

                print("BOOKED", command[1] + str(start + 1),
                      "to", command[1] + str(start + count))
            else:
                print("FAILED")

    elif command[0] == "BEST":
        count = int(command[1])
        booked = False

        for row in range(r):
            for start in range(s - count + 1):
                free = True

                for j in range(start, start + count):
                    if seats[row][j] == "X":
                        free = False
                        break

                if free:
                    for j in range(start, start + count):
                        seats[row][j] = "X"

                    row_name = chr(row + ord('A'))

                    print("BEST", row_name + str(start + 1),
                          "to", row_name + str(start + count))

                    booked = True
                    break

            if booked:
                break

        if not booked:
            print("HOUSEFULL")

for i in range(r):
    print(chr(i + ord('A')), "".join(seats[i]))
