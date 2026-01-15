# Split or Steal Tournament

## Overview

Split or Steal is a competitive game where different AI strategies battle against each other to determine which approach is most effective. Each player (strategy) competes in a round-robin tournament to maximize their score against all other competitors.

### The Game

In each round of the game:
- Two players face off
- Each player simultaneously decides to either **split** (cooperate) or **steal** (defect)
- The outcomes are:
  - **Both split**: Each player gets half the pot
  - **Both steal**: Neither player gets anything (mutual loss)
  - **One splits, one steals**: The stealer gets the entire pot, the splitter gets nothing

This creates the classic **Prisoner's Dilemma** scenario where individual incentive (to steal) conflicts with mutual benefit (to split).

### Tournament Structure

- All players compete against each other in a round-robin format
- Each matchup runs for a configurable number of rounds
- Players accumulate scores across all their matches
- Final rankings determine the best strategies

### Objective

The goal is to discover which strategy performs best overall. Will it be:
- **Aggressive strategies** like "always steal"?
- **Cooperative strategies** like "always split"?
- **Adaptive strategies** that respond to opponent behavior?
- **Probabilistic strategies** that mix cooperation and defection?

## Running the Tournament

```bash
python master.py -n 100 players/stealer.py players/spliter.py players/titfortat.py
```

Options:
- `-n, --rounds`: Number of rounds per match (required)
- `-p, --pot`: Pot size per round (default: 2)
- `--timeout`: Seconds to wait for player response (default: 1.0)
- `players`: Paths to player scripts to include in the tournament

## Available Strategies

- **stealer.py** - Always steals
- **spliter.py** - Always splits
- **titfortat.py** - Copies opponent's previous move
- **random_player.py** - Random choice each round
- **grudger.py** - Splits until opponent steals, then always steals
- **generous_titfortat.py** - Tit for tat with occasional forgiveness
- **alternator.py** - Alternates between split and steal
- **suspicious_titfortat.py** - Tit for tat but starts with steal
- **majority.py** - Plays opponent's most frequent move
- **joss.py** - Tit for tat with random betrayals

---

# Creating a Player for Split or Steal

## Communication Protocol

Players communicate with the master through stdin/stdout:

1. **First move**: The player must print their first move immediately upon startup
2. **Game loop**: After printing a move, the player reads the opponent's previous move from stdin
3. **Game termination**: An empty line (just `\n`) signals the game is over

### Valid moves
- `"split"` - cooperate and split the pot equally
- `"steal"` - take the entire pot, leaving opponent with nothing
- Anything else received from stdin means the game is over

## File Structure

Every player must follow this basic structure:

```python
import sys


def main():
    # Strategy: [Brief description of your strategy]
    # (Your initialization code here)
    
    print("split")  # First move
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        
        # Process opponent's move and decide your next move
        print(move)  # Your next move


if __name__ == "__main__":
    main()
```

## Naming Convention

- File should be named `{strategy_name}.py` (e.g., `spliter.py`, `stealer.py`, `titfortat.py`)
- Use lowercase with underscores for multi-word names (e.g., `generous_titfortat.py`)

## Strategy Comment

Each player must include a single-line comment describing their strategy at the beginning of the main function:

```python
def main():
    # Strategy: Brief, clear description of what this player does
```

Examples:
- `# Strategy: Always steals, regardless of opponent's moves`
- `# Strategy: Copies the opponent's previous move (starts with split)`
- `# Strategy: Splits until opponent steals, then always steals (holds a grudge)`

## Best Practices

1. **Use `sys.stdin.readline().strip()`** to read opponent moves
2. **Check for empty string** to detect game termination
3. **Print immediately** after making a decision (the master uses line buffering)
4. **Keep state minimal** - only track what you need for your strategy
5. **Use random module** if your strategy requires randomness (e.g., `import random`)

## Example: Tit for Tat

```python
import sys


def main():
    # Strategy: Copies the opponent's previous move (starts with split)
    print("split")
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        print(move)


if __name__ == "__main__":
    main()
```

## Example: Grudger

```python
import sys


def main():
    # Strategy: Splits until opponent steals, then always steals (holds a grudge)
    opponent_stole = False
    print("split")
    while True:
        move = sys.stdin.readline().strip()
        if move == "":
            break
        if move == "steal":
            opponent_stole = True
        if opponent_stole:
            print("steal")
        else:
            print("split")


if __name__ == "__main__":
    main()
```