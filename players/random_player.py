import random


def main():
    # Strategy: Randomly chooses split or steal with 50% probability each
    options = ["split", "steal"]
    while True:
        idx = random.randint(0, 1)
        print(options[idx])


if __name__ == "__main__":
    main()