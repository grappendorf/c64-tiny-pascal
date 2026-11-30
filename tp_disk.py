#!/usr/bin/env python3
# Baut tinypascal.d64: das Programm + die Beispiele aus tp_examples/*.pas
import glob, os, subprocess, tempfile
import tp_build

here = os.path.dirname(os.path.abspath(__file__))
d64 = os.path.join(here, "tinypascal.d64")
prg = tp_build.build()
open(os.path.join(here, "tinypascal.prg"), "wb").write(prg)
with tempfile.TemporaryDirectory() as tmp:
    cmd = ["c1541", "-format", "tiny pascal,tp", "d64", d64,
           "-write", os.path.join(here, "tinypascal.prg"), "tinypascal"]
    for src in sorted(glob.glob(os.path.join(here, "tp_examples", "*.pas"))):
        name = os.path.basename(src).lower()
        text = open(src).read().upper().replace("\n", "\r").encode()
        f = os.path.join(tmp, name)
        open(f, "wb").write(b"\x00\x28" + text)   # Ladeadresse $2800 + Text
        cmd += ["-write", f, name]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
subprocess.run(["c1541", d64, "-list"], check=True)
