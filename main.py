"""The funniest one-line late excuse I could fit in 160 characters."""

import os

LINE = (
    "I'm late because the elevator stopped at every floor to let my past "
    "decisions get in, and every single one of them wanted a word."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
