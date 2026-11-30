# Tiny Pascal for the C64

A small Turbo Pascal look-alike for the Commodore 64: full screen editor,
pull-down menus and a single pass compiler that produces native 6502 code.

The whole program was written by an AI (Claude Code with Fable 5.2) directly as
machine code. There is no assembler source: every byte is typed as a hex number
in `tp_build.py`.

Article: https://grappendorf.net/ai/tiny-pascal-for-the-c64.html

![Tiny Pascal](screenshots/menu-file.png)

## Files

| File | What it is |
|------|------------|
| `tp_build.py` | The hex listing (address + bytes of one instruction per line) and the checker. Builds `tinypascal.prg`. |
| `tp_disk.py` | Builds `tinypascal.d64` with the program and the examples. Needs `c1541` from VICE. |
| `tp_examples/*.pas` | Six example programs (hello, primes, guess, fact, stars, maze). |
| `tinypascal.prg` | The program (8442 bytes). |
| `tinypascal.d64` | Disk image with the program and the examples. |
| `tools/vt.py` | Test harness: starts VICE headless and sends keys, waits, screenshots and monitor commands. |
| `screenshots/` | The screenshots used in the article. |

## Build

```sh
python3 tp_build.py          # -> tinypascal.prg
python3 tp_disk.py           # -> tinypascal.prg + tinypascal.d64
```

`tp_build.py` is not an assembler. It copies the bytes and checks the hand
calculation: address continuity, instruction length per opcode, branch targets
(noted as `>XXXX`) and that JSR/JMP targets are instruction starts. It prints
`OK` or the first error.

Optional: `python3 tp_build.py out.prg demo.pas` builds a PRG with another demo
program in the editor.

## Run

```sh
x64sc tinypascal.d64
```

Or on a real C64: `LOAD "*",8` and `RUN`.

| Key | Function |
|-----|----------|
| F1 | Compile and run |
| F2 | Menu (cursor keys, RETURN, STOP/F2 closes) |
| F3 | New |
| F5 | Save |
| F7 | Load |
| RUN/STOP (Esc in VICE) | Stop a running program |

## Testing with VICE

```sh
python3 tools/vt.py tinypascal.d64 w:6 'k:\x88' w:1 'k:primes.pas\x0d' w:8 'k:\x85' w:3 s:out.png
```

Steps: `k:` keys into the keyboard buffer (F1=`\x85`, F2=`\x89`, F3=`\x86`,
F5=`\x87`, F7=`\x88`, lowercase letters), `w:` wait seconds, `s:` screenshot,
`m:` monitor command. Needs `x64sc` and `xvfb-run`.

## Memory map

| Address | Use |
|---------|-----|
| $0801 | BASIC stub `10 SYS 2061` |
| $080D–$27FF | Editor, compiler, runtime, menus, tables |
| $1600 | Keyword and symbol table (16 byte entries) |
| $2800–$7EFF | Program text (about 22000 characters) |
| $8000–$9FFF | Compiled code (8 KB, not checked) |
| $C000 / $C100 | Clipboard / search text |

## Limits

16 bit integers and global variables only. No arrays, strings, reals,
parameters or local variables. The size of the compiled code and the number of
names (about 100) are not checked. Quit doesn't ask if you saved your work.
