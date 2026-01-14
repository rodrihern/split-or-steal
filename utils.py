import selectors
import subprocess
import sys


def read_line_with_timeout(proc: subprocess.Popen, timeout_s: float) -> str | None:
    assert proc.stdout is not None


    sel = selectors.DefaultSelector()
    sel.register(proc.stdout, selectors.EVENT_READ)

    events = sel.select(timeout=timeout_s)
    sel.unregister(proc.stdout)
    sel.close()

    if not events:
        return None  # timeout

    line = proc.stdout.readline()
    if line == "":
        return None  # EOF
    return line.rstrip("\n")

def spawn_player(path: str) -> subprocess.Popen:
    # Usamos el mismo intérprete que corre el master + "-u" para no buffer
    return subprocess.Popen(
        [sys.executable, "-u", path],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        # stderr=subprocess.PIPE,
        text=True,      # trabaja con str, no bytes
        bufsize=1,      # line-buffered (ayuda con pipes)
    )

def cleanup(proc: subprocess.Popen): 
    try:
        if proc.stdin and not proc.stdin.closed:
            proc.stdin.close()
    except Exception:
        pass

    try:
        proc.wait(timeout=0.5)
    except Exception:
        proc.terminate()
        try:
            proc.wait(timeout=0.5)
        except Exception:
            proc.kill()
        

def play_game(path1: str, path2: str, rounds: int, pot: int, timeout: float ) -> list[int]:
    score1: int = 0
    score2: int = 0

    
    try:
        player1 = spawn_player(path1)
        player2 = spawn_player(path2)

        if not (player1.stdin and player2.stdin and player1.stdout and player2.stdout):
            return [0, 0] # no contest

        # game logic
        for i in range(0, rounds):
            move1 = read_line_with_timeout(player1, timeout)
            move2 = read_line_with_timeout(player2, timeout)
            if move1 == "split" and move2 == "split":
                score1 += pot // 2
                score2 += pot // 2
            elif move1 == "split" and move2 == "steal":
                score2 += pot
            elif move1 == "steal" and move2 == "split":
                score1 += pot
            elif not (move1 == "steal" and move2 == "steal"):
                # invalid move, game is no contest
                return [0, 0]

            # verbose
            # print(move1 + "  " + move2)

            # tell the players what the other guy did (wake them up)
            try:
                if i < rounds-1:
                    player1.stdin.write(move2 + "\n")
                    player1.stdin.flush()
                    player2.stdin.write(move1 + "\n")
                    player2.stdin.flush()
                else:
                    player1.stdin.write("\n")
                    player1.stdin.flush()
                    player2.stdin.write("\n")
                    player2.stdin.flush()
            except (BrokenPipeError, OSError):
                # One or both players exited early, that's ok
                pass

        # the game is over
        return [score1, score2]
    
    finally:
        if player1:
            cleanup(player1)
        if player2:
            cleanup(player2)


