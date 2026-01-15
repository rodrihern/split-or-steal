import sys

def main():
    """
    Grudger strategy: Always splits initially, but if the opponent steals once,
    plays steal for the rest of the game (holds a grudge).
    """
    opponent_stole = False
    print("split")
    
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        
        if move == "steal":
            opponent_stole = True
        
        if opponent_stole:
            print("steal")
        else:
            print("split")


if __name__ == "__main__":
    main()
