import sys

def main():
    for line in sys.stdin:
        line = line.strip()
        if line == "HELLO":
            print("soy b")
        elif line == "END":
            return

if __name__ == "__main__":
    main()
