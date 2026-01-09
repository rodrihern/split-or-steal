import argparse
import sys
from pathlib import Path
import utils


def main():
    # Parsing arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", "--rounds", type=int, required=True, help="number of rounds per match")
    parser.add_argument("-p", "--pot", type=int, default=2, help="pot size (default: 2)")
    parser.add_argument("--timeout", type=float, default=1.0, help="seconds to wait for player reply (default: 1.0)")
    parser.add_argument("players", nargs="+", help="paths to player scripts (e.g. players/a.py players/b.py ...)")

    args = parser.parse_args()

    if len(args.players) < 2:
        parser.error("You need at least 2 players")

    # Validación simple de paths
    for p in args.players:
        if not Path(p).is_file():
            parser.error(f"No file with path: {p}")

    print(f"rounds={args.rounds} pot={args.pot} players={args.players}")

    score = utils.play_game(args.players[0], args.players[1], args.rounds, args.pot, args.timeout)
   
    print("----Score----")
    print(f"Player 1: {score[0]}")
    print(f"Player 2: {score[1]}")






if __name__ == "__main__":
    main()

