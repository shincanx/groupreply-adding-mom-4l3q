import os
from pathlib import Path

TEXT = "I'm adding Mom — she'll read all 214 messages, pick a side, and ground someone."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
