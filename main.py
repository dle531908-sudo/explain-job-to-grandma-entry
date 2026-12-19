"""Writes the grandma job explanation to entry.txt."""

from os import environ
import pathlib

LINE = "I'm a gadget tester, which means I'm Grandma with a paycheck: I press every button, complain when it breaks, and keep complaining until it's fixed."


def destination():
    root = environ.get("MAKEFUN_OUTPUT_DIR")
    folder = pathlib.Path(root) if root else pathlib.Path(__file__).resolve().parent / "output"
    return folder / "entry.txt"


def main():
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == '__main__':
    main()
