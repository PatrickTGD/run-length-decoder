"""Fast run-length decoder.

Reads the one /input/<id>.in file (letter+count pairs, one LF) and
writes the decoded string plus one LF to /output/<id>.out.
Small inputs take a plain scan; large ones split letters from counts
with bytes.translate (both C loops) and expand into a bytearray.
No regex: importing re costs more than decoding a short line.
Revision: drop the compiled __pycache__ artifact from the repo;
the decoder itself and its output are unchanged.
"""
from os import listdir, makedirs


def decode(data):
    if len(data) < 2000:
        out = bytearray()
        num = 0
        cur = 0
        for byte in data:
            if byte > 96:  # a-z starts a new pair
                if cur:
                    out += bytes((cur,)) * num
                cur = byte
                num = 0
            elif byte > 47:  # a digit of the count
                num = num * 10 + byte - 48
        out += bytes((cur,)) * num
        return out
    letters = data.translate(None, b"0123456789\n")
    table = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)
    counts = map(int, data.translate(table).split())
    singles = [bytes((i,)) for i in range(97, 123)]
    out = bytearray()
    for letter, count in zip(letters, counts):
        out += singles[letter - 97] * count
    return out


def main():
    # The harness puts exactly one test file in /input.
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "wb") as fh:
        fh.write(decode(data))
        fh.write(b"\n")


if __name__ == "__main__":
    main()
