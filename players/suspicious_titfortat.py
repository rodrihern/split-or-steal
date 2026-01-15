import sys


def main():
    # Strategy: Tit for tat but starts with steal instead of split
    print("steal")
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        print(move)


if __name__ == "__main__":
    main()
