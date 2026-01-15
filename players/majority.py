import sys

def main():
    """
    Majority strategy: Tracks opponent's moves and plays what the opponent
    has played most frequently.
    """
    split_count = 0
    steal_count = 0
    
    print("split")  # Default first move
    
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        
        if move == "split":
            split_count += 1
        elif move == "steal":
            steal_count += 1
        
        # Play what opponent plays most frequently
        if split_count > steal_count:
            print("split")
        elif steal_count > split_count:
            print("steal")
        else:
            # If tied, default to split
            print("split")


if __name__ == "__main__":
    main()
