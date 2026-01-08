import argparse
import sys
import subprocess
import selectors
from pathlib import Path

def read_line_with_timeout(proc: subprocess.Popen, timeout_s: float) -> str | None:
    """
    Espera hasta timeout_s a que haya una línea en stdout del proceso.
    Devuelve la línea (sin '\n') o None si hubo timeout/EOF.
    """
    assert proc.stdout is not None
    assert proc.stdin is not None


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
        stderr=subprocess.PIPE,
        text=True,      # trabaja con str, no bytes
        bufsize=1,      # line-buffered (ayuda con pipes)
    )



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", "--rounds", type=int, required=True, help="number of rounds per match")
    parser.add_argument("-p", "--pot", type=int, default=2, help="pot size (default: 2)")
    parser.add_argument("--timeout", type=float, default=1.0, help="seconds to wait for player reply (default: 1.0)")
    parser.add_argument("players", nargs="+", help="paths to player scripts (e.g. players/a.py players/b.py ...)")

    args = parser.parse_args()

    if len(args.players) < 2:
        parser.error("Necesitás al menos 2 players")

    # Validación simple de paths
    for p in args.players:
        if not Path(p).is_file():
            parser.error(f"No existe el archivo: {p}")

    print(f"rounds={args.rounds} pot={args.pot} players={args.players}")

    procs = []
    try:
        # Spawn
        for p in args.players:
            proc = spawn_player(p)

            procs.append((p, proc))

        # Handshake: HELLO -> espero 1 línea de respuesta
        for path, proc in procs:
            proc.stdin.write("HELLO\n")
            proc.stdin.flush()

        for path, proc in procs:
            reply = read_line_with_timeout(proc, args.timeout)
            if reply is None:
                print(f"[ERROR] {path} no respondió a tiempo", file=sys.stderr)
                continue
            print(f"{path} -> {reply}")
            

    finally:
        # Cierre prolijo
        for _, proc in procs:
            try:
                if proc.stdin:
                    proc.stdin.write("END\n")
                    proc.stdin.flush()
                    proc.stdin.close()
            except Exception:
                pass

        for _, proc in procs:
            try:
                proc.wait(timeout=0.5)
            except Exception:
                proc.terminate()
                try:
                    proc.wait(timeout=0.5)
                except Exception:
                    proc.kill()

if __name__ == "__main__":
    main()

