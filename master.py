import argparse
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("-n", "--rounds", help="number of rounds", required=True, type=int)
    parser.add_argument("-p", "--pot", help="pot to split or steal", default=2, type=int)
    parser.add_argument("players", nargs="+", help="paths to the players scripts")
    args = parser.parse_args()

    if len(args.players) < 2:
        parser.error("Necesitas al menos 2 jugadores")

    rounds = args.rounds
    pot = args.pot
    players = args.players


    print(f"rounds: {rounds}")
    print(f"pot: {pot}")
    print(f"players: {players}")

    for player_path in players:
        subprocess.run([sys.executable, player_path])

if __name__ == "__main__":
    main()