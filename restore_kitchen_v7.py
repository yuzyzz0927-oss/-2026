#!/usr/bin/env python3
from pathlib import Path
import json,base64,hashlib
root=Path(__file__).resolve().parent
parts=[root/'assets/diner/kitchen-confirmed-v7'/f'part{i:02d}.js' for i in range(14)]
b=base64.b64decode(''.join(json.loads(p.read_text().split('=',1)[1].rstrip().removesuffix(';')) for p in parts),validate=True)
assert len(b)==15718418
assert hashlib.sha256(b).hexdigest()=='a9ce3f2fd742358a949a00e87d285698686f5e0146e16bd1e8a1502262b21c85'
(root/'kitchen-test-v7.html').write_bytes(b)
print('Verified original: kitchen-test-v7.html')
