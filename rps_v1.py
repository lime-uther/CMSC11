import random

def calculate_score(streak):
    if streak <= 10:
        return 100 * 20 ** ((streak-1)/9)
    else:
        return 2000

def win(score):
    global streak
    print("you win yay")

    streak += 1
    score += round(calculate_score(streak))

    return score


def tie():
    global streak

    print("you tie redo shi")
    streak = 0


def loose():
    global streak

    print("you loose womp womp")
    streak = 0


rps = [ "rock", "paper", "scissors" ]

health = 100
score  = 0
streak = 0

dhealth = 5

while True:

    user_rps = int(input("choice: "))
    bot_rps  = random.randint(0, 2)

    print("bot rps:",  rps[bot_rps])
    print("user rps:", rps[user_rps])

    # if (user_rps - bot_rps == -2) or (user_rps - bot_rps == 1):
    if (True):
        score = win(score)

    elif (user_rps == bot_rps):
        tie()

    else:
        loose()

    print("score:", score)
    print("streak:", streak)
    print("starting next round")
    print()
