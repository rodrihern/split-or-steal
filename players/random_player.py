import random

def main():
    options = ["split", "steal"]
    while True:
        idx = random.randint(0, 1)
        print(options[idx])



if __name__ == "__main__":
    main()