import sys

def main():
    """
    Joss strategy: Plays tit for tat but occasionally (5% of the time)
    randomly deviates to steal to test the opponent.
    """
    import random
    
    print("split")
    
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        
        # 5% chance to betray even if we're playing tit-for-tat
        if random.random() < 0.05:
            print("steal")
        else:
            print(move)


if __name__ == "__main__":
    main()
