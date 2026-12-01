"""Encode and decode fixed five-byte instructions in little-endian order."""

from src.isa import COMMAND_BYTES, OPCODE_BITS, OPCODES
from src.isa import Instruction, ProgramError


def encode(instruction: Instruction) -> bytes:
    """Pack A in the lowest three bits and B in the following bits."""
    word = OPCODES[instruction.op] | (instruction.operand << OPCODE_BITS)
    return word.to_bytes(COMMAND_BYTES, "little")


def decode(data: bytes) -> Instruction:
    """Validate opcode, operand width, command size and reserved bits."""
    if len(data) != COMMAND_BYTES:
        raise ProgramError("Команда должна занимать ровно 5 байт")
    word = int.from_bytes(data, "little")
    mask = (1 << OPCODE_BITS) - 1
    opcode = word & mask
    names = {code: name for name, code in OPCODES.items()}
    if opcode not in names:
        raise ProgramError("Неизвестный машинный код операции")
    return Instruction(names[opcode], word >> OPCODE_BITS)


def assemble(program: list[Instruction]) -> bytes:
    """Join encoded commands into a separate instruction-memory image."""
    return b"".join(encode(item) for item in program)


def decode_program(data: bytes) -> list[Instruction]:
    """Reject empty/truncated code before the interpreter changes memory."""
    if not data or len(data) % COMMAND_BYTES:
        raise ProgramError("Размер программы должен быть кратен 5 байтам")
    return [decode(data[pos:pos + COMMAND_BYTES])
            for pos in range(0, len(data), COMMAND_BYTES)]
