"""MIN must use memory[B], update the accumulator and preserve memory[B]."""

import unittest

from src.codec import assemble
from src.isa import Instruction
from src.machine import Machine
from src.parser import read_program


class MinTests(unittest.TestCase):
    def test_demonstration(self):
        machine = Machine()
        machine.run(assemble(read_program("examples/min.yaml")))
        self.assertEqual(machine.read(60), 193)
        self.assertEqual(machine.read(50), 193)

    def test_operand_order_and_equal_values(self):
        for left, right in [(3, 8), (8, 3), (193, 193), (0, 1)]:
            with self.subTest(left=left, right=right):
                machine = Machine()
                machine.acc = left
                machine.memory[50] = right
                machine.execute(Instruction("MIN", 50))
                self.assertEqual(machine.acc, min(left, right))
                self.assertEqual(machine.read(50), right)
