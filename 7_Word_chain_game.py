p = int(input())
n = int(input())

words = input().split()

seen = []
previous = ""
longest = ""
lost = False

for i in range(n):
    word = words[i].lower()

    player = (i % p) + 1
    turn = i + 1

    if len(word) < 3:
        print("Player", player, "loses at turn", turn, ": TOO SHORT")
        lost = True
        break

    elif i > 0 and word[0] != previous[-1]:
        print("Player", player, "loses at turn", turn, ": WRONG START")
        lost = True
        break

    elif word in seen:
        print("Player", player, "loses at turn", turn, ": REPEATED")
        lost = True
        break

    seen.append(word)
    previous = word

    if len(word) > len(longest):
        longest = word

if not lost:
    print("No one lost. Longest word:", longest)
