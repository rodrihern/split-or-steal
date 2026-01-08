import sys

def main():
    # Loop simple: responde a HELLO y termina con END o EOF
    for line in sys.stdin:
        line = line.strip()
        if line == "HELLO":
            print("soy a", flush=True)
        elif line == "END":
            return

if __name__ == "__main__":
    main()
