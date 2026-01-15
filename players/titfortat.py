import sys


def main():
    # Strategy: Copies the opponent's previous move (starts with split)
    print("split")
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        print(move)


if __name__ == "__main__":
    main()