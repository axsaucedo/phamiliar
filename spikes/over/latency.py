"""How long a key takes to come back through cat, with and without over.py round it. No window: a terminal of our own."""
import fcntl, os, pathlib, pty, select, statistics, struct, sys, termios, time
OVER = str(pathlib.Path(__file__).resolve().parent / "over.py")
def run(argv):
    pid, fd = pty.fork()
    if pid == 0:
        time.sleep(0.2); os.environ["MASCOT_SAY"] = "/dev/null/no" if False else os.path.abspath("tmp/latency.txt"); os.execvp(argv[0], argv)
    fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 130, 2080, 1320))
    time.sleep(2)
    while select.select([fd], [], [], 0.3)[0]: os.read(fd, 1 << 16)
    took = []
    for i in range(300):
        c = b"%c" % (97 + i % 26); a = time.perf_counter(); os.write(fd, c); got = b""
        while c not in got: got += os.read(fd, 1 << 16)
        took.append((time.perf_counter() - a) * 1000); time.sleep(0.003)
    os.kill(pid, 9); os.waitpid(pid, 0)
    return f"median {statistics.median(took):.3f} ms, 95 of 100 under {sorted(took)[285]:.3f} ms"
print("plain   ", run(["cat"]))
os.environ["MASCOT_REST"] = "0"
print("over.py ", run([sys.executable, OVER, "cat"]))
