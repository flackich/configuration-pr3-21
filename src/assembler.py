"""Stage 1 command-line assembler: display intermediate fields."""

import argparse
import json
import sys

from src.isa import ProgramError
from src.parser import read_program


def main(argv=None) -> int:
    """Parse assembly options and report input errors without a traceback."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ, вариант 21")
    parser.add_argument("--source", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args(argv)
    try:
        program = read_program(args.source)
    except (OSError, UnicodeError, ProgramError) as error:
        print("Ошибка:", error, file=sys.stderr)
        return 1
    if args.test:
        print(json.dumps([item.fields() for item in program], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
