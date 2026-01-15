import sys
import random


def main():
    # Strategy: Tit for tat but occasionally forgives (10% chance to split after opponent steals)
    print("split")
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        if move == "steal" and random.random() < 0.1:
            print("split")
        else:
            print(move)


if __name__ == "__main__":
    main()
