codes = input().upper().split()

menu = {
    "T": ["Tea", 10],
    "C": ["Coffee", 15],
    "S": ["Samosa", 12],
    "V": ["Vada", 8],
    "P": ["Puff", 20]
}

count = {}
invalid = 0
total = 0

for code in codes:
    if code in menu:
        if code in count:
            count[code] += 1
        else:
            count[code] = 1
    else:
        invalid += 1

for code in menu:
    if code in count:
        name = menu[code][0]
        price = menu[code][1]

        amount = count[code] * price
        total += amount

        print(name, "x", count[code], "=", amount)

print("Invalid codes:", invalid)
print("Total:", total)
