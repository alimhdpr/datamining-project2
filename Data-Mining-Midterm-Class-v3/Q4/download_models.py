"""One-time setup. Run in the directory containing weights.json."""
import json, hashlib, subprocess
from pathlib import Path
folder=Path('models')
folder.mkdir(exist_ok=True)
def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
for name,(url,sha) in json.loads(Path('weights.json').read_text()).items():
    target=folder/name
    if not target.exists():
        part=folder/(name+'.part')
        subprocess.run(['curl','-fL','--retry','3','-o',str(part),url],check=True)
        if digest(part)!=sha:raise ValueError('Check failed for '+name)
        part.rename(target)
    if digest(target)!=sha:raise ValueError('Unexpected local file '+name)
    print('OK',name)
