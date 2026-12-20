from .functions import runpyr, printpyr, reverse_print
from .languages import LangNotFound
from pathlib import Path
import argparse

BASE_DIR: Path = Path("pyranto/pyr_test_files").resolve()

def main() -> None:
    parser = argparse.ArgumentParser(
        prog="pyranto",
        description="Execute Python written in human languages.",
        epilog="Syntax: pyranto <mode> <file> <lang>, example: pyranto run hello.py tr"
    )
    
    parser.add_argument("mode", choices=["run", "print", "reverse"])
    parser.add_argument("file")
    parser.add_argument("lang")
    
    args = parser.parse_args()
    file: Path = BASE_DIR / args.file # forcing folder for now
    
    commands = {"run": runpyr, "print": printpyr, "reverse": reverse_print}
    try:
        commands[args.mode](file, args.lang)
    except LangNotFound as error:
        parser.error(str(error))
