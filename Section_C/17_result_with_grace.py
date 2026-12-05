n = int(input())

topper = ""
max_total = -1

for i in range(n):
    data = input().split()

    name = data[0]
    marks = list(map(int, data[1:]))

    failed = 0
    total = 0
    grace = False

    for j in range(5):
        if marks[j] < 35:
            failed += 1

    if failed == 1:
        for j in range(5):
            if marks[j] < 35 and marks[j] >= 30:
                marks[j] = 35
                grace = True

    total = sum(marks)

    if failed == 0 or grace:
        if grace:
            print(name + ": Total", total, "PASS (Grace)")
        else:
            print(name + ": Total", total, "PASS")

        if total > max_total:
            max_total = total
            topper = name

    else:
        print(name + ": Total", total, "FAIL")

if topper == "":
    print("Topper: none")
else:
    print("Topper:", topper)
