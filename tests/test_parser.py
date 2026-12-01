"""Intermediate-field examples and malformed YAML inputs."""

import unittest

from src.isa import Instruction, ProgramError
from src.parser import parse_program, read_program


class ParserTests(unittest.TestCase):
    def test_specification_fields(self):
        program = read_program("examples/spec.yaml")
        self.assertEqual([item.fields() for item in program], [
            {"A": 3, "B": 66}, {"A": 1, "B": 559},
            {"A": 6, "B": 806}, {"A": 7, "B": 315},
        ])

    def test_invalid_sources(self):
        sources = ["", "{}", "[", "- op: UNKNOWN", "- op: LOAD",
                   "- op: LOAD\n  value: true", "- op: LOAD\n  value: -1",
                   "- op: READ\n  offset: 2048",
                   "- op: STORE\n  address: 67108864",
                   "- op: MIN\n  address: 0\n  extra: 1"]
        for source in sources:
            with self.subTest(source=source):
                with self.assertRaises(ProgramError):
                    parse_program(source)

    def test_instruction_boundaries(self):
        for op, width in [("LOAD", 32), ("READ", 11),
                          ("STORE", 26), ("MIN", 26)]:
            with self.subTest(op=op):
                self.assertEqual(Instruction(op, 0).operand, 0)
                Instruction(op, (1 << width) - 1)
                with self.assertRaises(ProgramError):
                    Instruction(op, 1 << width)
