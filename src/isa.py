"""Instruction fields for variant 21; byte order is little-endian."""

from dataclasses import dataclass


OPCODE_BITS = 3
COMMAND_BYTES = 5
VALUE_BITS = 32
OFFSET_BITS = 11
ADDRESS_BITS = 26
MAX_VALUE = (1 << VALUE_BITS) - 1
MAX_ADDRESS = (1 << ADDRESS_BITS) - 1
OPCODES = {"LOAD": 3, "READ": 1, "STORE": 6, "MIN": 7}
FIELDS = {"LOAD": "value", "READ": "offset", "STORE": "address",
          "MIN": "address"}
WIDTHS = {"LOAD": VALUE_BITS, "READ": OFFSET_BITS,
          "STORE": ADDRESS_BITS, "MIN": ADDRESS_BITS}


class ProgramError(ValueError):
    """Invalid assembly, machine code or virtual-machine operation."""


@dataclass(frozen=True)
class Instruction:
    """Validated instruction with an opcode name and unsigned operand."""

    op: str
    operand: int

    def __post_init__(self):
        if self.op not in OPCODES:
            raise ProgramError("Неизвестная команда: " + self.op)
        limit = (1 << WIDTHS[self.op]) - 1
        if type(self.operand) is not int:
            raise ProgramError("Операнд должен быть целым числом")
        if not 0 <= self.operand <= limit:
            raise ProgramError("Операнд вне диапазона: " + self.op)

    def fields(self) -> dict[str, int]:
        """Return the specification's A and B intermediate fields."""
        return {"A": OPCODES[self.op], "B": self.operand}
