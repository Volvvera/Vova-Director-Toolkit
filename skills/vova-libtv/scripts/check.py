"""Report local availability without launching LibTV or opening account files."""
import os
from pathlib import Path
import shutil


def main():
    binary = "libtv.exe" if os.name == "nt" else "libtv"
    local = Path.home() / ".libtv" / binary
    installed = (local.is_file() and os.access(local, os.X_OK)) or shutil.which("libtv")
    root = Path(__file__).resolve().parents[2]
    codex = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    official = any((base / "libtv-cli" / "SKILL.md").is_file()
                   for base in (root, codex / "skills"))
    print("LibTV executable:", "found" if installed else "missing")
    print("Official LibTV skill:", "found" if official else "missing")
    print("Account, network and credits: not checked")


if __name__ == "__main__":
    main()
