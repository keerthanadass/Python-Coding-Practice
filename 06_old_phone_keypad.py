message = input()

keypad = {
    2: "abc",
    3: "def",
    4: "ghi",
    5: "jkl",
    6: "mno",
    7: "pqrs",
    8: "tuv",
    9: "wxyz"
}

letters = {}

for key in keypad:
    for i in range(len(keypad[key])):
        letter = keypad[key][i]
        letters[letter] = str(key) * (i + 1)

letters[" "] = "0"

result = []
total = 0
previous_key = ""

for ch in message:
    presses = letters[ch]
    current_key = presses[0]

    if current_key == previous_key and current_key != "0":
        total += 2

    result.append(presses)
    total += len(presses)

    previous_key = current_key

print(" ".join(result))
print(total)
