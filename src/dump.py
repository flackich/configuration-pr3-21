"""XML serialization of an inclusive data-memory range."""

from pathlib import Path
from xml.etree import ElementTree as ET

from src.isa import ProgramError
from src.machine import Machine, check_address


def validate_range(start: int, end: int) -> None:
    """Check both range boundaries before execution or output creation."""
    check_address(start)
    check_address(end)
    if start > end:
        raise ProgramError("Начало диапазона больше конца")


def save_dump(machine: Machine, path: str, start: int, end: int) -> None:
    """Include every requested cell, including zero-valued ones."""
    validate_range(start, end)
    root = ET.Element("memory", start=str(start), end=str(end))
    for address in range(start, end + 1):
        ET.SubElement(root, "cell", address=str(address),
                      value=str(machine.read(address)))
    ET.indent(root)
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(target, encoding="utf-8", xml_declaration=True)
