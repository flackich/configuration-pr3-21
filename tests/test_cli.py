"""CLI error handling and source-to-binary size reporting."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from src.assembler import main as assemble_main
from src.interpreter import main as interpret_main


class CliTests(unittest.TestCase):
    def test_missing_source_and_invalid_yaml(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "bad.yaml"
            output = str(Path(tmp) / "bad.bin")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(assemble_main([
                    "--source", str(source), "--output", output,
                ]), 1)
                source.write_text("- op: LOAD", encoding="utf-8")
                self.assertEqual(assemble_main([
                    "--source", str(source), "--output", output,
                ]), 1)
            self.assertFalse(Path(output).exists())

    def test_corrupt_binary_and_reversed_dump_range(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "bad.bin"
            source.write_bytes(b"bad")
            dump = str(Path(tmp) / "dump.xml")
            for start, end in [(0, 3), (3, 0), (-1, 0)]:
                with contextlib.redirect_stderr(io.StringIO()):
                    status = interpret_main([
                        "--input", str(source), "--dump", dump,
                        "--start", str(start), "--end", str(end),
                    ])
                self.assertEqual(status, 1)
                self.assertFalse(Path(dump).exists())

    def test_size_and_hex_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = str(Path(tmp) / "spec.bin")
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                status = assemble_main([
                    "--source", "examples/spec.yaml",
                    "--output", output, "--test",
                ])
            self.assertEqual(status, 0)
            self.assertEqual(Path(output).stat().st_size, 20)
            self.assertIn("20 байт", stdout.getvalue())
            self.assertIn("0x13, 0x02, 0x00, 0x00, 0x00", stdout.getvalue())
