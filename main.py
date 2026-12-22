"""Entry for make.fun: Your Fridge Writes Your Dating Profile.

Writes the single dating-profile line, in the fridge's voice, to
/output/entry.txt as required by the competition gate
(UTF-8 text, 1-200 characters).
"""

from pathlib import Path

LINE = (
    "He's employed, emotionally available, and still storing his ex's "
    "oat milk in me 'just in case,' so the girlfriend spot is open "
    "but the shelf space isn't."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
