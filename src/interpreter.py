"""Command-line interpreter with an inclusive XML memory dump."""

import argparse
import sys
from pathlib import Path

from src.dump import save_dump, validate_range
from src.isa import ProgramError
from src.machine import Machine


def main(argv=None) -> int:
    """Load instruction bytes, execute and save the selected memory range."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("--input", required=True)
    parser.add_argument("--dump", required=True)
    parser.add_argument("--start", required=True, type=int)
    parser.add_argument("--end", required=True, type=int)
    args = parser.parse_args(argv)
    try:
        validate_range(args.start, args.end)
        machine = Machine()
        machine.run(Path(args.input).read_bytes())
        save_dump(machine, args.dump, args.start, args.end)
    except (OSError, ProgramError) as error:
        print("Ошибка:", error, file=sys.stderr)
        return 1
    print("Дамп памяти сохранён:", args.dump)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
