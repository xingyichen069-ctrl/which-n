"""Run the nine finite checks. Run after reading the programs. No network required."""
from pathlib import Path
import subprocess
import sys

def main():
    full = "--full" in sys.argv
    for i in range(1, 10):
        filename = f"check{i:02d}.py"
        extra = {8: ["--six"], 9: ["--large"]}.get(i, []) if full else []
        print(f"\n[{filename}]", *extra, flush=True)
        subprocess.run([sys.executable, "-E", "-B", "-X", "utf8", filename, *extra],
                       cwd=Path(__file__).resolve().parent, check=True)
    print("\n9 / 9 completed.")

if __name__ == "__main__":
    main()
