"""Write the competition entry line to the output file.

Reads entry.txt shipped beside this script and copies its single line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, deterministic, no network.
"""

import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_CHARS = 120


def load_entry():
    """Read entry.txt and enforce the competition gate: 1-120 chars, UTF-8."""
    with open(os.path.join(HERE, "entry.txt"), "rb") as f:
        raw = f.read()
    line = raw.decode("utf-8").strip()
    if not line:
        raise ValueError("entry.txt is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d cap" % (len(line), MAX_CHARS))
    return line


def main():
    line = load_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(line)
    os.replace(tmp_path, out_path)
    with open(out_path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != line:
        raise ValueError("read-back mismatch after write")
    print("wrote", out_path, ":", line)
    print("chars:", len(line), "md5:", hashlib.md5(line.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
