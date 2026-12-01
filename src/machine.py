"""Separate instruction/data memories and an unsigned accumulator."""

from src.codec import decode_program
from src.isa import MAX_ADDRESS, ProgramError


def check_address(address: int) -> None:
    """Reject addresses beyond the unsigned 26-bit data address space."""
    if type(address) is not int or not 0 <= address <= MAX_ADDRESS:
        raise ProgramError("Адрес памяти вне диапазона")


class Machine:
    """Sparse zero-initialized data memory, independent of instruction bytes."""

    def __init__(self):
        self.acc = 0
        self.memory: dict[int, int] = {}

    def read(self, address: int) -> int:
        """Read an initialized cell or the default zero value."""
        check_address(address)
        return self.memory.get(address, 0)

    def execute(self, instruction) -> None:
        """Execute LOAD, READ and STORE; MIN is added in stage 4."""
        operand = instruction.operand
        if instruction.op == "LOAD":
            self.acc = operand
        elif instruction.op == "READ":
            self.acc = self.read(self.acc + operand)
        elif instruction.op == "STORE":
            check_address(operand)
            self.memory[operand] = self.acc
        else:
            raise ProgramError("MIN ещё не реализован на этапе 3")

    def run(self, code: bytes) -> None:
        """Execute decoded instructions sequentially until the code ends."""
        for instruction in decode_program(code):
            self.execute(instruction)
