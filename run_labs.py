"""Run the software checks with the same Python interpreter."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
for number in (2,4,5,6,7,8,9,10):
    script, = root.glob(f"{number:02}-*/*.py")
    print(f"\n[{script.parent.name}]",flush=True)
    subprocess.run([sys.executable,script.name],cwd=script.parent,check=True)
print("All eight software checks passed.")
