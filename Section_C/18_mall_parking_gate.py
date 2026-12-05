n = int(input())

inside = {}
collected = 0

for i in range(n):
    action, car, time = input().split()

    hour = int(time[:2])
    minute = int(time[3:])

    current = hour * 60 + minute

    if action == "IN":
        if car in inside:
            print(car, "ALREADY INSIDE")
        else:
            inside[car] = current

    else:
        if car not in inside:
            print(car, "NOT FOUND")

        else:
            entry = inside[car]
            stay = current - entry

            if stay <= 60:
                fee = 20
            else:
                extra = (stay - 60 + 59) // 60
                fee = 20 + extra * 10

            collected += fee

            print(car, "paid", fee, "for", stay, "min")

            del inside[car]

print("Still inside:", len(inside))
print("Collected:", collected)
