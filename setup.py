"""Install Vova roles locally. Optional --libtv fetches verified vendor archives."""
import argparse
import hashlib
import os
import platform
import shutil
import tempfile
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HASHES = {
    "libtv-cli-skill.zip": "40562CE8766B829899421638E225661260F0C2E9BFBC547F387C4D2EA36B81A5",
    "libtv-macos-arm64.zip": "5B17689EF399629150D28CD4E4DF2A8E77F2A173342D1E911328E83C8A1855FC",
    "libtv-macos-x64.zip": "EAFC6CF9FFB40C569CE0FF906DEBE05EF81EB866DE2B714FE569F0A351664FCC",
    "libtv-windows-amd64.zip": "502D2F7D0C7ED37AE010D2E8E26175C371E70DC0B344A17FD277E2E3C79F8335",
    "libtv-windows-arm64.zip": "7148DAB93D0DE47F7EAF328C26AB323444493C0B0B09073E51DD0F9F1B514A2A"
}


def target():
    system = platform.system()
    cpu = (os.environ.get("PROCESSOR_ARCHITEW6432") or platform.machine()).lower()
    if system not in ("Windows", "Darwin") or cpu not in ("arm64", "aarch64", "x86_64", "amd64"):
        raise SystemExit("Unsupported system or processor: " + system + " " + cpu)
    arm = cpu in ("arm64", "aarch64")
    if system == "Windows":
        return ("windows-arm64" if arm else "windows-amd64"), "libtv.exe"
    return ("macos-arm64" if arm else "macos-x64"), "libtv"


def unpack(name, dest):
    file = ROOT / "vendor" / name
    if not file.is_file():
        url = "https://liblibai-web-static.liblib.cloud/cli/1.2.2/" + name
        file = dest.parent / name
        with urllib.request.urlopen(url, timeout=90) as response, file.open("xb") as out:
            shutil.copyfileobj(response, out)
    if hashlib.sha256(file.read_bytes()).hexdigest().upper() != HASHES[name]:
        raise SystemExit("Archive mismatch: " + name)
    with zipfile.ZipFile(file) as archive:
        archive.extractall(dest)


def install(home, codex, variant, binary, apply, libtv=False):
    skills = codex / "skills"
    exe = home / ".libtv" / binary
    print("Target:", variant, "| Skills:", skills, "| CLI:", exe)
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        folders = sorted((ROOT / "skills").glob("vova-*"))
        if len(folders) != 8 or ROOT / "skills" / "vova-libtv" not in folders:
            raise SystemExit("Incomplete Vova toolkit.")
        for folder in folders:
            if not (folder / "SKILL.md").is_file():
                raise SystemExit("Missing SKILL.md: " + folder.name)
        for folder in folders:
            dest = skills / folder.name
            if dest.exists() or dest.is_symlink():
                print("PRESERVED (check version):", dest)
            elif apply:
                shutil.copytree(folder, dest)
                print("Installed:", dest.name)
            else:
                print("Ready:", dest.name)
        if not libtv:
            return
        official = skills / "libtv-cli"
        if not apply:
            print("Official skill:", "present" if (official / "SKILL.md").is_file() else "missing")
            print("CLI:", "present" if exe.is_file() or shutil.which("libtv") else "missing")
            return
        try:
            if not official.exists() and not official.is_symlink():
                unpack("libtv-cli-skill.zip", stage / "libtv-cli")
                if not (stage / "libtv-cli" / "SKILL.md").is_file():
                    raise SystemExit("Invalid LibTV skill archive.")
                shutil.copytree(stage / "libtv-cli", official)
                print("Installed official libtv-cli skill")
            if exe.exists() or exe.is_symlink() or shutil.which("libtv"):
                print("PRESERVED existing CLI. Check --version before use.")
                return
            unpack("libtv-" + variant + ".zip", stage / "bin")
            source, = (stage / "bin").rglob(binary)
        except (OSError, zipfile.BadZipFile) as error:
            raise SystemExit("LibTV setup failed. Vova skills remain available. "
                             "Check vendor access or use manual handoff: " + type(error).__name__)
        exe.parent.mkdir(parents=True, exist_ok=True)
        with source.open("rb") as src, exe.open("xb") as dst:
            shutil.copyfileobj(src, dst)
        exe.chmod(0o755)
        print("Installed LibTV CLI 1.2.2")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install", action="store_true", help="Install missing items only")
    parser.add_argument("--libtv", action="store_true", help="Include LibTV CLI and its skill from the vendor")
    options = parser.parse_args()
    home = Path.home()
    install(home, Path(os.environ.get("CODEX_HOME") or home / ".codex"), *target(), options.install, options.libtv)
    print("Restart Codex. See README.md for LibTV setup." if options.install else "Check only. No installation performed.")
