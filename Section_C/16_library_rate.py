n = int(input())

total_fine = 0

for i in range(n):
    name, taken, returned = input().split()

    taken = int(taken)
    returned = int(returned)

    if returned < taken:
        print(name + ": INVALID")

    else:
        days = returned - taken
        fine = 0

        if days > 14:
            if days <= 21:
                fine = (days - 14) * 2
            else:
                fine = 7 * 2 + (days - 21) * 5

        if fine > 100:
            fine = 100

        total_fine += fine

        print(name + ":", days, "days, fine", fine)

print("Collected:", total_fine)
