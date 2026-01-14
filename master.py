import argparse
import sys
from pathlib import Path
import utils
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Player:
    path: str
    score: int = 0

    @property
    def name(self):
        return Path(self.path).stem
    
    def __str__(self) -> str:
        return f"{self.name} -> {self.score}"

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

    players = [Player(p) for p in args.players]

    # I want the players to play each other as well
    for i, p1 in enumerate(players):
        for p2 in players[i:]:
            score = utils.play_game(p1.path, p2.path, args.rounds, args.pot, args.timeout)

            print("----Score----")
            print(f"{p1.name}: {score[0]}")
            print(f"{p2.name}: {score[1]}")
            print("-------------")

            p1.score += score[0]
            p2.score += score[1]

    print("\n\n---- FINAL SCORES ----")

    ranking = sorted(players, key=lambda p: p.score, reverse=True)
    for k, p in enumerate(ranking, start=1):
        print(f"{k}. {p}")








if __name__ == "__main__":
    main()

