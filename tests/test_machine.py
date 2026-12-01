"""Copy program, zero memory, errors and XML boundary checks."""

import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from src.codec import assemble
from src.dump import save_dump, validate_range
from src.isa import Instruction, MAX_ADDRESS, MAX_VALUE, ProgramError
from src.machine import Machine
from src.parser import read_program


class MachineTests(unittest.TestCase):
    def test_copy_array(self):
        machine = Machine()
        machine.run(assemble(read_program("examples/copy.yaml")))
        self.assertEqual([machine.read(200+i) for i in range(4)],
                         [8, 66, 193, 300])
        self.assertEqual(machine.read(99), 0)

    def test_address_overflow(self):
        machine = Machine()
        machine.execute(Instruction("LOAD", MAX_VALUE))
        with self.assertRaises(ProgramError):
            machine.execute(Instruction("READ", 1))
        with self.assertRaises(ProgramError):
            machine.read(MAX_ADDRESS + 1)

    def test_xml_inclusive_range(self):
        machine = Machine()
        machine.memory[2] = 66
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "memory.xml"
            save_dump(machine, str(path), 1, 3)
            cells = ET.parse(path).getroot().findall("cell")
            self.assertEqual([cell.get("value") for cell in cells],
                             ["0", "66", "0"])
        with self.assertRaises(ProgramError):
            validate_range(3, 1)
