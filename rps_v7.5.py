import os
import time
import random

## STATS

HEALTH = 100
STREAK = 0
SCORE  = 0

D_SCORE  = 100
D_HEALTH = 20

WEIGHTS = [1/3, 1/3, 1/3] # [rock, paper, scissors]

ADJUSTMENT_INTERVAL = 1

## LAYOUT (every screen position comes from here, so you only edit one place)
##
## rows (y)                                      columns (x)
##  0       top border                            0        left border
##  1       header: round / score / streak        1-42     box interior (42 wide)
##  2       divider                               43       right border
##  3-13    arena (11 rows)                       45-50    HP box (bars at x=47)
##  14      divider
##  15      result / error message
##  16      divider
##  17      "PREDICTIONS:"
##  18-20   rock / paper / scissors bars
##  21      divider
##  22      input prompt
##  23      bottom border
##  25+     free space for the adjustment menu

W        = 42   # interior width of the main box

HEADER_Y = 1

ARENA_L_X = 1   # left  hand frame
ARENA_R_X = 22  # right hand frame
ARENA_Y   = 3

HP_X      = 47
HP_Y      = 4   # first of the 10 bar rows
HP_PCT_X  = 45
HP_PCT_Y  = 15

MSG_Y     = 15
PRED_Y    = 18
BAR_W     = 20
INPUT_Y   = 22
BELOW_Y   = 25


def build_background():
    top     = "┌" + "─" * W + "┐"
    divider = "├" + "─" * W + "┤"
    bottom  = "└" + "─" * W + "┘"
    row     = lambda s="": "│" + s.ljust(W) + "│"

    lines = [
        top,                                        #  0
        row(),                                      #  1  header (filled by display_stats)
        divider + " ┌────┐",                        #  2
        row() + " │ HP │",                          #  3
        *[row() + " │ ░░ │" for _ in range(10)],    #  4-13
        divider + " └────┘",                        # 14
        row(),                                      # 15  messages
        divider,                                    # 16
        row(" PREDICTIONS:"),                       # 17
        row(), row(), row(),                        # 18-20
        divider,                                    # 21
        row(),                                      # 22  input
        bottom,                                     # 23
    ]

    return "\n".join(lines)


background_box = build_background()

PRED_LABELS = ["[R] ROCK", "[P] PAPER", "[S] SCISSORS"]


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def move_cursor_to(x, y, lb=False, cl=False):
    if cl:
        print(f"\033[{y+1};{x+1}H\033[2K", end="")

    else:
        print(f"\033[{y+1};{x+1}H", end="\n" if lb else "")


def input_at(x, y, text):

    # wipe only the interior so the box borders survive
    move_cursor_to(1, y)
    print(" " * W, end="")

    move_cursor_to(x, y)
    choice = input(text).strip().lower()

    return choice


def show_message(text, y=MSG_Y):
    move_cursor_to(1, y)
    print(text.center(W))


def clear_below():
    move_cursor_to(0, BELOW_Y)
    print("\033[J", end="")


def print_frame_at(x, y, frame):
    lines = frame.split("\n")

    for i in range(len(lines)):
        move_cursor_to(x, y+i)
        print(lines[i])


def play_animation(player_choice, bot_choice):

    windup_Lframes = open("frames/windup_Lframes.txt", "r").read().split("####\n")
    windup_Rframes = open("frames/windup_Rframes.txt", "r").read().split("####\n")

    rps_Lframes    = open("frames/rps_Lframes.txt", "r").read().split("####\n")
    rps_Rframes    = open("frames/rps_Rframes.txt", "r").read().split("####\n")

    i = 0
    while True:

        print_frame_at(ARENA_L_X, ARENA_Y, windup_Lframes[i % len(windup_Lframes)])
        print_frame_at(ARENA_R_X, ARENA_Y, windup_Rframes[i % len(windup_Rframes)])

        cycles = 3

        if i < cycles * (len(windup_Lframes) - 1):
            i += 1

        else:
            print_frame_at(ARENA_L_X, ARENA_Y, rps_Lframes[player_choice])
            print_frame_at(ARENA_R_X, ARENA_Y, rps_Rframes[bot_choice])

            break

        time.sleep(0.1)


def win():
    global SCORE

    show_message("YOU WIN!!")

    SCORE += 100


def tie():
    show_message("Oh! you tied...")


def lose():
    show_message("YOU LOSE :(")


def display_predictions():
    for i, label in enumerate(PRED_LABELS):
        filled = round(WEIGHTS[i] * BAR_W)
        bar    = "█" * filled + "░" * (BAR_W - filled)

        move_cursor_to(1, PRED_Y + i)
        print(f" {label:<12} {bar} {WEIGHTS[i] * 100:5.1f}%".ljust(W))


def display_stats():
    hp = max(0, min(100, HEALTH))

    # header
    move_cursor_to(1, HEADER_Y)
    print(f"   Round {ADJUSTMENT_INTERVAL:03d} | SCORE {SCORE:05d} | STREAK {STREAK:03d}   ")

    # HP bar (10 rows, fills from the bottom)
    filled_rows = round(hp / 10)
    for i in range(10):
        move_cursor_to(HP_X, HP_Y + i)
        print("██" if i >= 10 - filled_rows else "░░")

    # HP percent under the HP box
    move_cursor_to(HP_PCT_X, HP_PCT_Y)
    print(f"{hp}%".center(6))

    display_predictions()


def combat_scene():

    while True:

        player_choice = input_at(2, INPUT_Y, "Choice: ")
        bot_choice    = random.randint(0, 2)

        match player_choice:

            case "rock"     | "a" | "r": player_choice = 1
            case "paper"    | "b" | "p": player_choice = 2
            case "scissors" | "c" | "s": player_choice = 3

            case "exit" | "quit" | "out": 

                move_cursor_to(0, BELOW_Y, lb=True)
                exit()

        try:
            player_choice = int(player_choice) - 1

            if not 0 <= player_choice <= 2:
                raise ValueError
            
        except ValueError:
            show_message("That's not a move gang...")
            continue

        show_message("")

        play_animation(player_choice, bot_choice)

        results = [tie, win, lose]
        results[(player_choice - bot_choice) % 3]()

        break


def adjustment_scene():

    ADJUSTMENTS = [
        (n := round(random.uniform(5, 8),   2), f'+{n}% Rock Chance',     lambda n=n: change_probability(n, 0), '+r,-p,-s'),
        (n := round(random.uniform(5, 8),   2), f'+{n}% Paper Chance',    lambda n=n: change_probability(n, 1), '-r,+p,-s'),
        (n := round(random.uniform(5, 8),   2), f'+{n}% Scissors Chance', lambda n=n: change_probability(n, 2), '-r,-p,+s'),
        (n := round(random.uniform(-8, -5), 2), f'{n}% Rock Chance',      lambda n=n: change_probability(n, 0), '-r,+p,+s'),
        (n := round(random.uniform(-8, -5), 2), f'{n}% Paper Chance',     lambda n=n: change_probability(n, 1), '+r,-p,+s'),
        (n := round(random.uniform(-8, -5), 2), f'{n}% Scissors Chance',  lambda n=n: change_probability(n, 2), '+r,+p,-s'),
        (n := random.randint(15, 25),           f'+{n} Health', lambda n=n: add_health(n), '+h')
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

    # the menu goes under the box so it never overwrites the layout
    clear_below()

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

    clear_below()


def change_probability(d, i):
    WEIGHTS[i] += d * 0.01
    WEIGHTS[(i-1)%3] -= d * 0.01 / 2
    WEIGHTS[(i+1)%3] -= d * 0.01 / 2


def add_health(d):
    global HEALTH
    HEALTH += d


##################################################################################
##################################################################################

clear_screen()
print(background_box)
display_stats()

while HEALTH > 0:

    combat_scene()
    display_stats()

    if ADJUSTMENT_INTERVAL % 5 == 0:
        adjustment_scene()

    ADJUSTMENT_INTERVAL += 1
    display_stats()

move_cursor_to(0, BELOW_Y, lb=True)
