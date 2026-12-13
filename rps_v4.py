import os
import time
import random

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def move_cursor_to(x, y, lb=False, cl=False):
    if cl:
        print(f"\033[{y+1};{x+1}H\033[2K", end="")

    else:
        print(f"\033[{y+1};{x+1}H", end="\n" if lb else "")


def input_at(x, y, text):

    move_cursor_to(x, y, cl=True)
    choice = input(text).strip().lower()

    return choice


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

        print_frame_at(1, 1, windup_Lframes[i % len(windup_Lframes)])
        print_frame_at(22, 1, windup_Rframes[i % len(windup_Rframes)])

        cycles = 3

        if i < cycles * (len(windup_Lframes) - 1):
            i += 1

        else:
            print_frame_at(1, 1, rps_Lframes[player_choice])
            print_frame_at(22, 1,   rps_Rframes[bot_choice])

            break

        time.sleep(0.01)

def update_stats():
    global score

    move_cursor_to(53, 8)
    print(score)

def win():
    global score

    move_cursor_to(17, 2)
    print("YOU WIN!!")

    score += 100

def tie():
    move_cursor_to(15, 2)
    print("Oh! you tied...")


def lose():
    move_cursor_to(16, 2)
    print("YOU LOSE :(")


background_box = """
┌──────────────────────────────────────────┐                 
│                                          │ Rock     [1|a|r]
│                                          │ Paper    [2|b|p]
│                                          │ Scissors [3|c|s]
│                                          │                 
│                                          │                 
│                                          │ Health:         
│                                          │ Streak:         
│                                          │ Score:          
│                                          │                 
│                                          │                 
│                                          │ Round:          
└──────────────────────────────────────────┘                 
""".strip()

score = 0

##################################################################################
##################################################################################

clear_screen()
print(background_box)

while True:

    player_choice = input_at(1, 14, "Choice: ")
    bot_choice    = random.randint(0, 2)

    match player_choice:

        case "rock"     | "a" | "r": player_choice = 1
        case "paper"    | "b" | "p": player_choice = 2
        case "scissors" | "c" | "s": player_choice = 3

        case "exit" | "quit" | "out": 

            move_cursor_to(1, 15, lb=True)
            exit()

    try:
        player_choice = int(player_choice) - 1

        if not 0 <= player_choice <= 2:
            raise ValueError
        
    except ValueError:
        move_cursor_to(1, 15)

        print("That's not a move gang...")
        continue

    move_cursor_to(1, 15, cl=True)

    # play_animation(player_choice, bot_choice)

    results = [tie, win, lose]
    results[(player_choice - bot_choice) % 3]()

    update_stats()
