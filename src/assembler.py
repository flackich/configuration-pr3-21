"""Command-line YAML-to-binary assembler for variant 21."""

import argparse
import sys
from pathlib import Path

from src.codec import assemble, encode
from src.isa import ProgramError
from src.parser import read_program


def main(argv=None) -> int:
    """Write binary output and display specification bytes in test mode."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ, вариант 21")
    parser.add_argument("--source", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args(argv)
    try:
        program = read_program(args.source)
        data = assemble(program)
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    except (OSError, UnicodeError, ProgramError) as error:
        print("Ошибка:", error, file=sys.stderr)
        return 1
    print("Размер двоичного файла:", len(data), "байт")
    if args.test:
        for item in program:
            print(", ".join(f"0x{byte:02X}" for byte in encode(item)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
