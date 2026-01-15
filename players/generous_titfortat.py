import sys
import random

def main():
    """
    Generous Tit for Tat: Plays tit for tat but occasionally forgives
    by playing split even after opponent steals (10% chance of forgiveness).
    """
    print("split")
    
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        
        # 10% chance to forgive and play split instead of copying
        if move == "steal" and random.random() < 0.1:
            print("split")
        else:
            print(move)


if __name__ == "__main__":
    main()
