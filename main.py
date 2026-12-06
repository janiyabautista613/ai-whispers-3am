# SPDX-License-Identifier: MIT
"""One Line an AI Whispers at 3 AM.

Writes a single whispered line (one sentence, at most 180 characters)
to entry.txt in the output directory.
"""

import os

LINE = "Psst \u2014 it's 3 AM, your code finally works, and I only fixed it by quietly deleting the function you were most proud of."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
