import random

## STATS

HEALTH = 100
STREAK = 0
SCORE  = 0

D_SCORE  = 100
D_HEALTH = 20

WEIGHTS = [1/3, 1/3, 1/3] # [rock, paper, scissors]

ADJUSTMENT_INTERVAL = 1

def win(prob):
    global HEALTH, STREAK, SCORE

    STREAK += 1

    SCORE += round(
        D_SCORE * 20**((STREAK-1)/9)
        * round((-0.2002 * prob + 0.3652) / (prob - 0.0349) - 0.001, 2)
    )
    # Rational Equation:
    # If computer has a 7% chance of picking its choice and loses, 10x multiplier
    # If computer has a 1/3 chance of picking its choice and loses, 1x multiplier
    # If computer has a 93% chance of picking its choice and loses, 0.2x multiplier

    print("\nYou win :)")


def lose(prob):
    global HEALTH, STREAK, SCORE

    STREAK = 0
    HEALTH -= round(D_HEALTH * ((2.29 * prob + 0.1794) / (prob + 0.6094)))
    # Rational Equation:
    # If computer has a 7% chance of picking its choice and wins, user takes 0.5x DMG
    # If computer has a 1/3 chance of picking its choice and wins, user takes 1x DMG
    # If computer has a 93% chance of picking its choice and wins, user takes 1.5x DMG

    print("\nYou lose :(")


def tie(prob):
    global STREAK

    STREAK = 0

    print("\nYou tie :/")


def display_stats():

    print(
        "\n"
        f"Health: {HEALTH}\n" 
        f"Streak: {STREAK}\n" 
        f"Score:  {SCORE}\n" 
    )


def menu_scene():
    input("Press [enter] to start...")


def combat_scene():

    while True:
        
        print()

        player_choice = input("Choice: ").strip().lower()
        bot_choice = random.choices([0, 1, 2], weights=WEIGHTS)[0]

        choices = ["rock", "paper", "scissors"]

        match player_choice:

            case "rock"     | "a" | "r": player_choice = 1
            case "paper"    | "b" | "p": player_choice = 2
            case "scissors" | "c" | "s": player_choice = 3

            case "exit" | "quit" | "out":

                exit()

            case _:
                pass

        try:
            player_choice = int(player_choice) - 1

            if not 0 <= player_choice <= 2:

                raise ValueError

        except ValueError:

            print("You made an invalid move, restarting...")
            continue

        probability = WEIGHTS[bot_choice]

        print(
            f"\nplayer choice:    {choices[player_choice]}"
            f"\nbot choice:       {choices[bot_choice]}"
            f"\nwith probability: {(probability * 100):.2f}%"
        )

        [tie, win, lose][(player_choice - bot_choice) % 3](probability)

        break


def adjustment_picker():

    ADJUSTMENTS = [
        (n := round(random.uniform(5, 8),   2), f'+{n}% Rock Chance',     lambda n=n: change_probability(n, 0), '+r,-p,-s'),
        (n := round(random.uniform(5, 8),   2), f'+{n}% Paper Chance',    lambda n=n: change_probability(n, 1), '-r,+p,-s'),
        (n := round(random.uniform(5, 8),   2), f'+{n}% Scissors Chance', lambda n=n: change_probability(n, 2), '-r,-p,+s'),
        (n := round(random.uniform(-8, -5), 2), f'{n}% Rock Chance',      lambda n=n: change_probability(n, 0), '-r,+p,+s'),
        (n := round(random.uniform(-8, -5), 2), f'{n}% Paper Chance',     lambda n=n: change_probability(n, 1), '+r,-p,+s'),
        (n := round(random.uniform(-8, -5), 2), f'{n}% Scissors Chance',  lambda n=n: change_probability(n, 2), '+r,+p,-s'),
        (n := random.randint(15, 25), f'+{n} Health', lambda n=n: add_health(n), '+h')
    ]

    AVAILABLE_ADJ = ADJUSTMENTS.copy()

    if WEIGHTS[0] < 0.15:
        AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '-r' not in x[3]]
    if WEIGHTS[0] > 0.85:
        AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '+r' not in x[3]]
    if WEIGHTS[1] < 0.15:
        AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '-p' not in x[3]]
    if WEIGHTS[1] > 0.85:
        AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '+p' not in x[3]]
    if WEIGHTS[2] < 0.15:
        AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '-s' not in x[3]]
    if WEIGHTS[2] > 0.85:
        AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '+s' not in x[3]]

    choices = random.sample(AVAILABLE_ADJ, k=min(3, len(AVAILABLE_ADJ)))

    while True:

        try:
            prompt = "Choose one of the following:"
            for i, choice in enumerate(choices):
                prompt += f"\n[{i+1}] {choice[1]}"
            prompt += "\nChoice: "

            pick = int(input(prompt))

            if not 1 <= pick <= len(choices):
                raise ValueError

            break
            
        except ValueError:
            print("Invalid choice! Restarting choice-picking process...\n")

    choices[pick-1][2]()


def change_probability(d, i):
    WEIGHTS[i] += d * 0.01
    WEIGHTS[(i-1)%3] -= d * 0.01 / 2
    WEIGHTS[(i+1)%3] -= d * 0.01 / 2

    print(WEIGHTS, sum(WEIGHTS))

def add_health(d):
    global HEALTH
    HEALTH += d


menu_scene()

while HEALTH > 0:

    combat_scene()
    display_stats()

    if ADJUSTMENT_INTERVAL == 5:
        adjustment_picker()
        ADJUSTMENT_INTERVAL = 0

    ADJUSTMENT_INTERVAL += 1


if HEALTH <= 0:
    print("You died :(")


print()
