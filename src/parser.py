"""Parse the documented YAML assembly language using safe_load."""

from pathlib import Path

import yaml

from src.isa import FIELDS, Instruction, ProgramError


def parse_command(command: object) -> Instruction:
    """Reject unknown keys, missing operands and non-integer values."""
    if not isinstance(command, dict):
        raise ProgramError("Каждая команда должна быть YAML-объектом")
    op = command.get("op")
    if not isinstance(op, str) or op not in FIELDS:
        raise ProgramError("Допустимы LOAD, READ, STORE и MIN")
    field = FIELDS[op]
    if set(command) != {"op", field}:
        raise ProgramError("Для " + op + " нужны только op и " + field)
    return Instruction(op, command[field])


def parse_program(text: str) -> list[Instruction]:
    """Translate a nonempty YAML sequence into instruction objects."""
    try:
        content = yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise ProgramError("Некорректный YAML: " + str(error)) from error
    if not isinstance(content, list) or not content:
        raise ProgramError("Программа должна быть непустым списком")
    return [parse_command(command) for command in content]


def read_program(path: str) -> list[Instruction]:
    """Read a UTF-8 YAML source file."""
    return parse_program(Path(path).read_text(encoding="utf-8"))
