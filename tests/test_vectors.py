"""Assemble, execute and read XML results for all three task vectors."""

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from src.assembler import main as assemble_main
from src.interpreter import main as interpret_main


class VectorTests(unittest.TestCase):
    def test_three_end_to_end_programs(self):
        expected = json.loads(Path("examples/expected.json").read_text())
        for name, values in expected.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                binary = str(Path(tmp) / "program.bin")
                dump = str(Path(tmp) / "dump.xml")
                with contextlib.redirect_stdout(io.StringIO()):
                    status = assemble_main([
                        "--source", "examples/" + name + ".yaml",
                        "--output", binary,
                    ])
                    self.assertEqual(status, 0)
                    status = interpret_main([
                        "--input", binary, "--dump", dump,
                        "--start", "200", "--end", "209",
                    ])
                    self.assertEqual(status, 0)
                cells = ET.parse(dump).getroot().findall("cell")
                actual = [int(cell.get("value")) for cell in cells]
                self.assertEqual(actual, values["output"])
                self.assertEqual(actual, [min(x, 193) for x in values["input"]])
