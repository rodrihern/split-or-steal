import sys


def main():
    # Strategy: Plays whichever move the opponent has played most frequently
    split_count = 0
    steal_count = 0
    print("split")
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        if move == "split":
            split_count += 1
        elif move == "steal":
            steal_count += 1
        if split_count > steal_count:
            print("split")
        elif steal_count > split_count:
            print("steal")
        else:
            print("split")


if __name__ == "__main__":
    main()
