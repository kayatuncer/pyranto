from .functions import runpyr, printpyr, reverse_print
from .languages import LangNotFound
from pathlib import Path
import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="pyranto",
        description="Execute Python written in human languages.",
        epilog="Syntax: pyranto <mode> <file> <lang>, example: pyranto run hello.py tr"
    )
    
    parser.add_argument("mode", choices=["run", "print", "reverse"])
    parser.add_argument("file", type=Path)
    parser.add_argument("lang")
    
    args = parser.parse_args()
    
    commands = {"run": runpyr, "print": printpyr, "reverse": reverse_print}
    try:
        commands[args.mode](args.file, args.lang)
    except LangNotFound as error:
        parser.error(str(error))
