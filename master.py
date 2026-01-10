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

    scores: list[int] = [0] * len(args.players)

    # I want the players to play each other as well
    for i, p1 in enumerate(args.players):
        for j, p2 in enumerate(args.players[i:], start=i):
            score = utils.play_game(p1, p2, args.rounds, args.pot, args.timeout)

            scores[i] += score[0]
            scores[j] += score[1]
        
            print("----Score----")
            print(f"{p1}: {score[0]}")
            print(f"{p2}: {score[1]}")
            print("-------------")

    print("\n\n---- FINAL SCORES ----")

    for i, player in enumerate(args.players):
        print(f"{player} -> {scores[i]}")








if __name__ == "__main__":
    main()

