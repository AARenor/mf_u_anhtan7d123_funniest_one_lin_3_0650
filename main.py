import os
import sys
from pathlib import Path

TEXT = "Mine vibrates. The nightstand has filed a complaint."


def output_dir() -> Path:
    return Path(os.environ["MAKEFUN_OUTPUT_DIR"] if "MAKEFUN_OUTPUT_DIR" in os.environ else os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
