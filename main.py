"""One Line, Real Laughs: Life With AI Assistants.

Writes the single judged line to entry.txt in the output directory.
The gate requires UTF-8 text of 1 to 140 characters; the line below
is 132 characters, one scene, with the reversal in the final clause.
"""

import os
from pathlib import Path

LINE = (
    "I let my AI plan Mom's 70th birthday; it sent her, my sisters, "
    "and Dad a calendar invite titled 'Annual Performance Review: Mother.'"
)


def main() -> None:
    # Self-check against the gate so an edit can never ship an invalid line.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line outside gate limits"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
