"""Self-Incriminating Bug Lines: The Long Comedy Jam — make.fun text entry.

Competition: u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b
Gate: /output/entry.txt, UTF-8, 1-200 characters.

Judge criteria, in order:
1. Subject line of a software bug report; reporter obviously to blame.
2. Laugh for an ordinary reader; situation, not a tech in-joke.
3. Reporter's blunder unmistakable from the line alone.
4. Sharp, one breath, turn on the last words.
5. Concrete, fresh, specific silly mistake.

Lever changed this iteration: instant clarity + a specific repeated number
(214, stated twice so the warning the reporter ignored is quoted back at
them) + a deadpan two-word final beat ("It did.") instead of a cleverer
tech-flavoured twist.

Self-judge note: 12 candidates judged pairwise in both orders against the
criteria above; this line beat the resignation-timer, drove-the-marathon,
and smart-lock-ex's-birthday lines on instant clarity, the specific
repeated number, and the deadpan final beat. No candidate needed any
software knowledge to land, which criterion 2 demands.
"""

import os
from pathlib import Path

ENTRY = "Bug: app deleted all 214 photos after I tapped 'Delete all 214 photos' to see if it meant it. It did."


def main() -> None:
    # One breath, one line: reject embedded newlines so the subject-line
    # form (criterion 1) survives the write exactly as judged.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {output_dir / 'entry.txt'} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
