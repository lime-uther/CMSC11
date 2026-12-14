import random

## STATS

HEALTH = 100
STREAK = 0
SCORE  = 0

D_SCORE  = 100
D_HEALTH = 20

WEIGHTS = [1, 1, 2] # [rock, paper, scissors]

def win():
    global HEALTH, STREAK, SCORE

    STREAK += 1

    SCORE += D_SCORE

    print("\nYou win :)")


def lose():
    global HEALTH, STREAK, SCORE

    STREAK = 0
    HEALTH -= D_HEALTH

    # change probability here

    print("\nYou lose :(")


def tie():
    global HEALTH, STREAK, SCORE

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

        probability = WEIGHTS[bot_choice] / sum(WEIGHTS)

        print(
            f"\nplayer choice:    {choices[player_choice]}"
            f"\nbot choice:       {choices[bot_choice]}"
            f"\nwith probability: {(probability * 100):.2f}%"
        )

        [tie, win, lose][(player_choice - bot_choice) % 3]()

        break


menu_scene()

while HEALTH > 0:

    combat_scene()
    display_stats()


if HEALTH <= 0:
    print("You died :(")


print()
