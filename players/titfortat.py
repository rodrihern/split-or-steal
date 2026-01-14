import sys

def main():
    print("split")
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break

        print(move)



if __name__ == "__main__":
    main()