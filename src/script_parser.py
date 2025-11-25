# src/script_parser.py
import re
from typing import List, Dict

LINE_PATTERN = re.compile(r"^(Alice|Bob)\s*:\s*(.+)$")

def parse_script(script: str) -> List[Dict[str, str]]:
    lines = []
    for raw_line in script.splitlines():
        raw_line = raw_line.strip()
        if not raw_line:
            continue
        m = LINE_PATTERN.match(raw_line)
        if not m:
            # You can log / skip / append to previous line here if needed
            continue
        speaker, text = m.groups()
        lines.append({"speaker": speaker, "text": text})
    return lines
