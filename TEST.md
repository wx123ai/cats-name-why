# TEST.md — Your Cat's Name and Why It's Called That

Entry text (exact, 167 characters, 167 bytes, no trailing newline, one line):

> My cat is called Biscuit because we found him as a ginger kitten asleep in the biscuit tin, crumbs on his whiskers, and he still tries to climb into every tin we open.

Gate (RULES.txt): `/output/entry.txt` must be UTF-8 text of 1–280 characters,
not only white space, one line of plain text giving the cat's name and why
it is called that. This entry is 167 characters, non-whitespace, single line.

## Local tests (2026-12-07)

Run from `~/workspace/makefun/cats-name-why/`:

```sh
rm -rf out out2 && mkdir -p out out2
MAKEFUN_OUTPUT_DIR=out python3 main.py    # wrote out/entry.txt (167 characters)
MAKEFUN_OUTPUT_DIR=out2 python3 main.py   # wrote out2/entry.txt (167 characters)
cmp out/entry.txt out2/entry.txt          # BYTE-IDENTICAL: yes
python3 -m py_compile main.py             # OK
python3 main.py                           # wrote /output/entry.txt (167 characters)
```

Results:

- Run 1 and run 2 both write 167 bytes, `cmp` byte-identical: yes.
- `entry.txt` decodes as UTF-8, 167 characters, 0 newline characters,
  non-whitespace, exact match against the text in `main.py`.
- SHA-256 of `entry.txt`:
  `58bb01434043fef045077c993a44fffc8d2da3d7db9fd30998012f6e27567e9d`
- Default path also verified: plain `python3 main.py` (no
  `MAKEFUN_OUTPUT_DIR`) writes `/output/entry.txt`, same SHA-256.
- `main.py` uses only the standard library (`os`, `sys`, `pathlib`); no
  network, random, or clock use.

## Kit check

Kit downloaded to `~/workspace/makefun/kit-cats-name/` (kit.zip,
8,805,616 bytes, HTTP 200) and unpacked; `RULES.txt` read in full.
Competition `u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0`,
deadline 2026-12-07T17:30:00Z (2026-12-08 01:30 Asia/Shanghai).
No submission made from this subagent — local build only.
