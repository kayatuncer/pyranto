"""Check that repeated Python names have consistent translations."""

import argparse
import sys
from pathlib import Path

if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pyranto.languages import read_descriptor


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("descriptor", type=Path)
    args = parser.parse_args()
    try:
        read_descriptor(args.descriptor)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
    print(f"{args.descriptor}: consistent translations")


if __name__ == "__main__":
    main()
