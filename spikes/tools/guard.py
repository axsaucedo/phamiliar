"""Closes a trial window however its script ends: guard.py SCRIPT_PID SECONDS CONFIG DAEMON_PID. It looks twice a second whether the
script is still there and the time not over. Then it ends the window that was opened with that config, and the daemon, by their pids."""
import os, signal, subprocess, sys, time
script, secs, conf, daemon = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4])
def there(pid, words=""):
    r = subprocess.run(["ps", "-o", "command=", "-p", str(pid)], capture_output=True, text=True)
    return r.returncode == 0 and words in r.stdout
end = time.time() + secs
while there(script) and time.time() < end: time.sleep(0.5)
for _ in range(20):  # one that was just asked for may still be on its way
    pids = subprocess.run(["pgrep", "-f", f"MacOS/ghostty.*{conf}"], capture_output=True, text=True).stdout.split()
    for pid in pids: os.kill(int(pid), signal.SIGTERM)
    if pids: break
    time.sleep(0.25)
if there(daemon, os.path.dirname(conf)): os.kill(daemon, signal.SIGTERM)
