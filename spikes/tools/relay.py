"""relay.py FILE COMMAND...: a terminal between the terminal and a program, for tests. What is appended to FILE arrives as if it were
typed. The real reports of the focus are kept back, since the window of a test is always behind."""
import fcntl, os, pty, select, signal, sys, termios, time, tty

hand = os.open(sys.argv[1], os.O_RDONLY | os.O_CREAT, 0o600)
pid, fd = pty.fork()
if pid == 0:
    time.sleep(0.05)
    os.execvp(sys.argv[2], sys.argv[2:])
size = lambda *_: fcntl.ioctl(fd, termios.TIOCSWINSZ, fcntl.ioctl(0, termios.TIOCGWINSZ, bytes(8)))
size()
signal.signal(signal.SIGWINCH, size)
tty.setraw(0)
while True:
    ready = select.select([0, fd], [], [], 0.01)[0]
    b = os.read(hand, 1 << 16)
    if b: os.write(fd, b)
    for f in ready:
        try: b = os.read(f, 1 << 16)
        except OSError: sys.exit()
        if not b: sys.exit()
        if f == 0: b = b.replace(b"\x1b[I", b"").replace(b"\x1b[O", b"")
        while b: b = b[os.write(fd if f == 0 else 1, b):]
