import selectors
import subprocess


def read_line_with_timeout(proc: subprocess.Popen, timeout_s: float) -> str | None:
    """
    Espera hasta timeout_s a que haya una línea en stdout del proceso.
    Devuelve la línea (sin '\n') o None si hubo timeout/EOF.
    """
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