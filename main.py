"""Entry for make.fun bounty u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.

Writes one line — the washing machine's first-person excuse for keeping
one sock — to /output/entry.txt (OUTPUT_PATH overrides for local tests).
"""

import os
from pathlib import Path

# Revised after the pairwise round (see BUILD-BRIEF.md): the draft's
# "six years on my spin cycle" put the owner on the cycle; this wording
# keeps the duration on the machine and lands the gunk at the end.
LINE = (
    "I kept the grey ankle sock as rent: six years of spin cycles "
    "and you still have not wiped the black gunk off my door seal."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank or padded"
    assert not (LINE.startswith('"') and LINE.endswith('"')), "no wrapping quotes"
    assert not (LINE.startswith("'") and LINE.endswith("'")), "no wrapping quotes"

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
