"""Write the entry line for make.fun's 'Your Mom's Most Repeated Line'.

The program resolves the output directory from MAKEFUN_OUTPUT_DIR
(falling back to an output/ folder next to this script) and writes the
single entry line to entry.txt.
"""

import os
import sys

LINE = (
    "Halo, udah makan belum? Jangan begadang, jangan lupa makan, "
    "jangan lupa salat \u2014 tiap telepon dari mama selalu mulai begitu."
)


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
