import sys

def main():
    """
    Suspicious Tit for Tat: Starts with steal instead of split,
    then copies opponent's moves.
    """
    print("steal")
    
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        
        print(move)


if __name__ == "__main__":
    main()
