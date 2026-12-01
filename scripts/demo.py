"""Run three real assembly/binary/XML pipelines and verify task results."""

import json
from pathlib import Path
from xml.etree import ElementTree as ET

from src.assembler import main as assemble_main
from src.interpreter import main as interpret_main


def main() -> None:
    """Save all demonstration outputs under the ignored output directory."""
    expected = json.loads(Path("examples/expected.json").read_text())
    for name, values in expected.items():
        binary = "output/" + name + ".bin"
        dump = "output/" + name + ".xml"
        if assemble_main(["--source", "examples/" + name + ".yaml",
                          "--output", binary]):
            raise SystemExit(1)
        if interpret_main(["--input", binary, "--dump", dump,
                           "--start", "200", "--end", "209"]):
            raise SystemExit(1)
        cells = ET.parse(dump).getroot().findall("cell")
        actual = [int(cell.get("value")) for cell in cells]
        if actual != values["output"]:
            raise SystemExit("Неверный результат: " + name)
        print(name, actual, "OK")


if __name__ == "__main__":
    main()
