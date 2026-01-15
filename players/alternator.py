import sys

def main():
    """
    Alternator strategy: Alternates between split and steal.
    """
    moves = ["split", "steal"]
    turn = 0
    print(moves[turn % 2])
    
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        
        turn += 1
        print(moves[turn % 2])


if __name__ == "__main__":
    main()
