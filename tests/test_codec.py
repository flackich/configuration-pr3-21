"""Exact specification bytes, boundary roundtrips and corrupt binaries."""

import unittest

from src.codec import assemble, decode, decode_program, encode
from src.isa import Instruction, ProgramError, WIDTHS
from src.parser import read_program


class CodecTests(unittest.TestCase):
    def test_specification_bytes(self):
        expected = ["13 02 00 00 00", "79 11 00 00 00",
                    "36 19 00 00 00", "DF 09 00 00 00"]
        program = read_program("examples/spec.yaml")
        for item, text in zip(program, expected):
            with self.subTest(op=item.op):
                self.assertEqual(encode(item), bytes.fromhex(text))
        self.assertEqual(len(assemble(program)), 20)

    def test_boundary_roundtrips(self):
        for op, width in WIDTHS.items():
            for operand in [0, 1, (1 << width) - 1]:
                item = Instruction(op, operand)
                self.assertEqual(decode(encode(item)), item)

    def test_bad_code(self):
        for code in [b"", b"x", bytes(5), bytes.fromhex("01 40 00 00 00")]:
            with self.subTest(code=code):
                with self.assertRaises(ProgramError):
                    decode_program(code)
