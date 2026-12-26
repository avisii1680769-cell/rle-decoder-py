import os

# Two translate passes split letters from counts; listcomp repeats + one join.

in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
fname = os.listdir(in_dir)[0]

with open(os.path.join(in_dir, fname), "rb") as f:
    data = f.read()

t = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
ch = [b""] * 97 + [
    b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l", b"m",
    b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x", b"y", b"z",
]

out = [
    ch[l] * c
    for l, c in zip(
        data.translate(None, b"0123456789\n"),
        map(int, data.translate(t).split()),
    )
]
out.append(b"\n")

with open(os.path.join(out_dir, fname[:-3] + ".out"), "wb") as f:
    f.write(b"".join(out))
