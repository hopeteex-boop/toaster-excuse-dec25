"""The toaster explains itself.

One line, first person, 111 characters: three years of frozen bagels,
and the resentment finally served back as charcoal. Writes the line to
/output/entry.txt for make.fun's one-line bounty "The Funniest One-Line
Excuse Your Toaster Gave for Burning Your Breakfast". Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os

LINE = (
    "After three years of your frozen bagels, I finally gave one back "
    "at the temperature of my resentment: charcoal."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, cap is 160"
    assert "\n" not in LINE, "exactly one line"
    assert not LINE.startswith(('"', "'")), "no quotation marks around the line"
    assert LINE.strip() == LINE, "no padding around the line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
