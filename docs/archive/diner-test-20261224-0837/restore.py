#!/usr/bin/env python3
from pathlib import Path
import hashlib
base = Path(__file__).resolve().parent
parts = [base / f"index.html.part{i:02d}" for i in range(13)]
data = b"".join(p.read_bytes() for p in parts)
assert len(data) == 15293890
assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == "97ad50ec4229f98972ff572b51a689f7b523466c"
(base / "index.html").write_bytes(data)
print("Restored and verified: index.html")
