import sys, subprocess, time, socket, os
img = sys.argv[1]; steps = sys.argv[2:]
p = subprocess.Popen(["xvfb-run", "-a", "x64sc", "-default", "-warp", "+sound", "-remotemonitor",
    "-remotemonitoraddress", "ip4://127.0.0.1:6510", "-autostartprgmode", "1", img],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def mon(cmd):
    for _ in range(40):
        try:
            s = socket.create_connection(("127.0.0.1", 6510), timeout=2); break
        except OSError: time.sleep(0.25)
    s.sendall((cmd + "\n").encode()); time.sleep(0.3)
    s.settimeout(0.5); out = b""
    try:
        while True:
            d = s.recv(4096)
            if not d: break
            out += d
    except OSError: pass
    s.sendall(b"x\n"); time.sleep(0.2); s.close()
    return out.decode(errors="replace")
try:
    time.sleep(6)
    for st in steps:
        k, _, v = st.partition(":")
        if k == "k": mon('keybuf ' + v)
        elif k == "w": time.sleep(float(v))
        elif k == "s": mon(f'screenshot "{v}" 2')
        elif k == "m": print(mon(v))
finally:
    try: mon("quit")
    except Exception: pass
    time.sleep(0.5); p.kill()
