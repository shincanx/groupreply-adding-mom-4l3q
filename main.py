import os
from pathlib import Path

TEXT = "I'm adding Mom — she'll read all 214 messages, pick a side, and ground someone."


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
