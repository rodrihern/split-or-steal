import sys
import random


def main():
    # Strategy: Tit for tat but occasionally (5% chance) randomly betrays to test opponent
    print("split")
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        if random.random() < 0.05:
            print("steal")
        else:
            print(move)


if __name__ == "__main__":
    main()
