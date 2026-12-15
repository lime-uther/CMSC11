import os
import time
import random

########################################################
### PLAYER STATS (ALONG WITH OTHER GLOBAL VARIABLES) ###
########################################################

HEALTH = 100
STREAK = 0
SCORE  = 0
ROUND  = 0

D_SCORE  = 100
D_HEALTH = 10

FRAMES = dict()

WEIGHTS = [1/3, 1/3, 1/3] # [rock, paper, scissors]

SPLASH_SCREEN = """
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
             █▀█ █▀█ █▀▀ █▄▀             
             █▀▄ █▄█ █▄▄ █ █             
                                         
           █▀█ ▄▀█ █▀█ █▀▀ █▀█           
           █▀▀ █▀█ █▀▀ ██▄ █▀▄           
                                         
        █▀ █▀▀ █ █▀ █▀ █▀█ █▀█ █▀        
        ▄█ █▄▄ █ ▄█ ▄█ █▄█ █▀▄ ▄█        
                        
~~~~~~ A GAME OF PREDICTION & RISK ~~~~~~
""".strip()

background_box = """
┌─────────────────────────────────────────┐ ┌────┐  ┌───────────────────────────┐ 
│  ROUND     | SCORE         | STREAK     │ │ HP │  │ INSTRUCTIONS:             │ 
├─────────────────────────────────────────┤ │    │  │                           │ 
│                                         │ │    │  │ [ 1 | a | r ] ROCK        │ 
│                                         │ │    │  │ [ 2 | b | p ] PAPER       │ 
│                                         │ │    │  │ [ 3 | c | s ] SCISSORS    │ 
│                                         │ │    │  │                           │ 
│                                         │ │    │  │ EXIT GAME                 │ 
│                                         │ │    │  │ [exit | quit | out ]      │ 
│                                         │ │    │  │                           │ 
│                                         │ │    │  │                           │ 
│                                         │ │    │  │ Every [5] Rounds, you     │ 
│                                         │ └────┘  │ have the option to alter  │ 
│                                         │         │ the probability of your   │ 
├─────────────────────────────────────────┴──────┐  │ opponent's next move, or  │ 
│ PREDICTIONS:                                   │  │ the chance to recover hp. │ 
│                                                │  │                           │ 
│ [R] ROCK                                       │  │                           │ 
│ [P] PAPER                                      │  │ But be careful, a lower   │ 
│ [S] SCISSORS                                   │  │ probability means you get │ 
│                                                │  │ more damage when your     │ 
├────────────────────────────────────────────────┤  │ opponent wins against you │ 
│                                                │  │ with that move.           │ 
└────────────────────────────────────────────────┘  └───────────────────────────┘  
""".strip()



#############################################
### EASTHETIC FUNCTIONS (HANDLES VISUALS) ###
#############################################

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def move_cursor_to(x, y, cl=False):
    if cl:
        print(f"\033[{y+1};{x+1}H\033[2K", end="")

    else:
        print(f"\033[{y+1};{x+1}H", end="")


def input_at(x, y, text):

    move_cursor_to(0, y, cl=True)
    print(background_box.split("\n")[y])

    move_cursor_to(x, y)
    choice = input(text).strip().lower()

    return choice


def print_frame_at(x, y, frame):
    lines = frame.split("\n")

    for i in range(len(lines)):
        move_cursor_to(x, y+i)
        print(lines[i])

def load_frames():
    f1 = open("frames/windup_Lframes.txt", "r")
    f2 = open("frames/windup_Rframes.txt", "r")
    f3 = open("frames/rps_Lframes.txt", "r")
    f4 = open("frames/rps_Rframes.txt", "r")

    FRAMES["windup_Lframes"] = f1.read().split("####\n")
    FRAMES["windup_Rframes"] = f2.read().split("####\n")
    FRAMES["rps_Lframes"] = f3.read().split("####\n")
    FRAMES["rps_Rframes"] = f4.read().split("####\n")

    f1.close()
    f2.close()
    f3.close()
    f4.close()


def play_animation(player_choice, bot_choice, skip=False):

    windup_Lframes = FRAMES["windup_Lframes"]
    windup_Rframes = FRAMES["windup_Rframes"]
    rps_Lframes = FRAMES["rps_Lframes"]
    rps_Rframes = FRAMES["rps_Rframes"]

    print_frame_at(1,3, "\n".join([" " * 41] * 11))

    if (skip):
        print_frame_at(1, 3, rps_Lframes[player_choice])
        print_frame_at(21, 3,   rps_Rframes[bot_choice])

        results = [tie, win, lose]
        results[(player_choice - bot_choice) % 3](0, stat_change=False)

        return


    i = 0
    while True:

        print_frame_at(1,  3, windup_Lframes[i % len(windup_Lframes)])
        print_frame_at(21, 3, windup_Rframes[i % len(windup_Rframes)])

        cycles = 3

        if i < cycles * (len(windup_Lframes) - 1):
            i += 1

        else:
            print_frame_at(1, 3, rps_Lframes[player_choice])
            print_frame_at(21, 3,   rps_Rframes[bot_choice])

            break

        time.sleep(0.08)



######################################################
### COMBAT RESULT FUNCTIONS (HANDLES STAT CHANGES) ###
######################################################

def win(prob, stat_change=True):
    global HEALTH, STREAK, SCORE

    if stat_change:
        STREAK +=1

        SCORE += round(
            D_SCORE * 20**((STREAK-1)/9)
            * round((-0.2002 * prob + 0.3652) / (prob - 0.0349) - 0.001, 2)
        )

        # Rational Equation:
        # If computer has a 7% chance of picking its choice and loses, 10x multiplier
        # If computer has a 1/3 chance of picking its choice and loses, 1x multiplier
        # If computer has a 93% chance of picking its choice and loses, 0.2x multiplier

    move_cursor_to(17, 4)
    print("YOU WIN!!")


def lose(prob, stat_change=True):
    global HEALTH, STREAK, SCORE

    if stat_change:
        STREAK = 0
        HEALTH -= round(D_HEALTH * ((2.29 * prob + 0.1794) / (prob + 0.6094)))

        # Rational Equation:
        # If computer has a 7% chance of picking its choice and wins, user takes 0.5x DMG
        # If computer has a 1/3 chance of picking its choice and wins, user takes 1x DMG
        # If computer has a 93% chance of picking its choice and wins, user takes 1.5x DMG

    move_cursor_to(16, 4)
    print("YOU LOSE :(")


def tie(prob, stat_change=True):
    global STREAK

    if stat_change:
        STREAK = 0

    move_cursor_to(14, 4)
    print("Oh! you tied...")



#############################################################
### DISPLAY FUNCTIONS (SHOWCASES AND UPDATES INFORMATION) ###
#############################################################

def display_stats():
    hp = max(0, min(100, HEALTH))

    move_cursor_to(9, 1)
    print(f"{ROUND:>3}")

    move_cursor_to(21, 1)
    print(f"{SCORE:>7}")

    move_cursor_to(38, 1)
    print(f"{STREAK:>3}")

    move_cursor_to(44, 13)
    print(f"{HEALTH:>4}%")


    filled_rows = round(hp / 9)

    for i in range(9):
        move_cursor_to(46, 3 + i)
        print("██" if i >= 9 - filled_rows else "░░")


def display_probability():
    for i in range(3):
        bar_width = 26

        filled = round(WEIGHTS[i] * bar_width)
        bar    = "█" * filled + "░" * (bar_width - filled)

        move_cursor_to(15, 17 + i)
        print(f"{bar} {WEIGHTS[i] * 100:5.1f}%")



##########################################################
### DIFFERENT GAME SCENES (REFRESHES CURRENT DISPLAYS) ###
##########################################################

def refresh():
    move_cursor_to(0, 0)
    clear_screen()

    print(background_box)

    display_stats()
    display_probability()


def combat_scene():
    global ROUND

    while True:

        player_choice = input_at(2, 22, "Choice: ")
        bot_choice = random.choices([0, 1, 2], weights=WEIGHTS)[0]

        probability   = WEIGHTS[bot_choice]

        match player_choice:

            case "rock"     | "a" | "r": player_choice = 1
            case "paper"    | "b" | "p": player_choice = 2
            case "scissors" | "c" | "s": player_choice = 3

            case "exit" | "quit" | "out": 

                move_cursor_to(2, 22)
                print("Exiting Game...")

                move_cursor_to(1, 24)
                print()

                exit()

            case _:
                pass

        try:
            player_choice = int(player_choice) - 1

            if not 0 <= player_choice <= 2:
                raise ValueError
            
        except ValueError:
            move_cursor_to(1, 25)

            print("Invalid Choice!")
            continue

        break

    ROUND += 1
    display_stats()

    move_cursor_to(1, 25, cl=True)
    play_animation(player_choice, bot_choice)

    results = [tie, win, lose]
    results[(player_choice - bot_choice) % 3](probability)

    return player_choice, bot_choice


def adjustment_scene(player_choice, bot_choice):
    refresh()

    def change_probability(d, i):
        WEIGHTS[i] += d * 0.01
        WEIGHTS[(i-1)%3] -= d * 0.01 / 2
        WEIGHTS[(i+1)%3] -= d * 0.01 / 2

        display_probability()


    def add_health(d):
        global HEALTH
        HEALTH += d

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

    if WEIGHTS[0] < 0.15: AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '-r' not in x[3]]
    if WEIGHTS[0] > 0.85: AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '+r' not in x[3]]
    if WEIGHTS[1] < 0.15: AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '-p' not in x[3]]
    if WEIGHTS[1] > 0.85: AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '+p' not in x[3]]
    if WEIGHTS[2] < 0.15: AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '-s' not in x[3]]
    if WEIGHTS[2] > 0.85: AVAILABLE_ADJ = [x for x in AVAILABLE_ADJ if '+s' not in x[3]]

    choices = random.sample(AVAILABLE_ADJ, k=min(3, len(AVAILABLE_ADJ)))

    while True:

        try:
            move_cursor_to(2, 4)

            print("Choose one of the following:")

            for i, choice in enumerate(choices):
                move_cursor_to(2, 6+i)
                print(f"[ {i+1} | {["a","b","c"][i]} ] {choice[1]}")

            pick = input_at(2, 22, "Choice: ")

            match pick:

                case  "a": pick = 1
                case  "b": pick = 2
                case  "c": pick = 3

                case "exit" | "quit" | "out": 

                    move_cursor_to(2, 22)
                    print("Exiting Game...")

                    move_cursor_to(1, 24)
                    print()

                    exit()

                case _:
                    pass

            pick = int(pick)

            if not 1 <= pick <= len(choices):
                raise ValueError

            break
            
        except ValueError:
            move_cursor_to(1, 25)

            print("Invalid choice!")

    refresh()

    move_cursor_to(2, 25, cl=True)

    choices[pick-1][2]()

    play_animation(player_choice, bot_choice, skip=True)
    display_stats()



################################################
### MAIN GAME CODE (FUNCTION CALLS END HERE) ###
################################################

refresh()
load_frames()

print_frame_at(1, 3, SPLASH_SCREEN)

while HEALTH > 0:

    player_choice, bot_choice = combat_scene()
    display_stats()

    if ROUND % 5 == 0:
        move_cursor_to(2, 22)

        input("Probability Scene. Press [Enter] to continue...")
        adjustment_scene(player_choice, bot_choice)

move_cursor_to(2, 22)
print("Oh you died...")

move_cursor_to(1, 24)
print()
