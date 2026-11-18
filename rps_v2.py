import os
import time
import random

def move_cursor_to(x, y):
    print(f"\033[{y+1};{x+1}H", end="")


def clear_after(x, y):
    print(f"\033[{y+1};{x+1}H\033[2K ", end="")


def print_frame_at(x, y, frame):
    lines = frame.split("\n")

    for i in range(len(lines)):
        move_cursor_to(x, y+i)
        print(lines[i])


windup_Lframes = open("frames/windup_Lframes.txt", "r").read().split("####\n")
windup_Rframes = open("frames/windup_Rframes.txt", "r").read().split("####\n")

rps_Lframes    = open("frames/rps_Lframes.txt", "r").read().split("####\n")
rps_Rframes    = open("frames/rps_Rframes.txt", "r").read().split("####\n")

background_box = """
┌──────────────────────────────────────────┐
│                                          │
│                                          │
│                                          │ Rock     [1|a|r]
│                                          │ Paper    [2|b|p]
│                                          │ Scissors [3|c|s]
│                                          │                
│                                          │
│                                          │                
│                                          │ Health:  
│                                          │ Score:   
└──────────────────────────────────────────┘
""".strip()

##############################################################################
##############################################################################

os.system("clear")

print(background_box)

i = 0
while True:
    print_frame_at(1, 1, windup_Lframes[i % len(windup_Lframes)])
    print_frame_at(22, 1, windup_Rframes[i % len(windup_Rframes)])

    if i < 3 * (len(windup_Lframes) - 1):
        i += 1
    else:

        print_frame_at(1, 1, rps_Lframes[random.randint(0,2)])
        print_frame_at(22, 1, rps_Rframes[random.randint(0,2)])

        i = 0

        move_cursor_to(45, 1)
        test = input("Choice: ").lower()
        clear_after(45, 1)

        if test == "exit":
            move_cursor_to(0, 13)
            exit()

        exit()

    time.sleep(0.1)

