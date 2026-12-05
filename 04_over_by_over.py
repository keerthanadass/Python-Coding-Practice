balls = input().split()

total = 0
wickets = 0
over_runs = 0
legal_balls = 0
over = 1

for ball in balls:

    if ball == "Wd" or ball == "Nb":
        total += 1
        over_runs += 1

    else:
        legal_balls += 1

        if ball == "W":
            wickets += 1
        else:
            runs = int(ball)
            total += runs
            over_runs += runs

    if legal_balls == 6:
        print("Over", over, ":", over_runs,
              "runs, Score", str(total) + "/" + str(wickets))

        over += 1
        over_runs = 0
        legal_balls = 0

if legal_balls > 0 or over_runs > 0:
    print("Over", over, "(" + str(legal_balls) + " balls):",
          over_runs, "runs, Score", str(total) + "/" + str(wickets))
