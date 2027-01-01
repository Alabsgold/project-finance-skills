"""Install or check Codex or Claude Code skills using Python 3. Never replace different files."""
import argparse
import os
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
CODEX = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare files without installing")
    parser.add_argument("--target", choices=("codex", "claude"), default="codex")
    options = parser.parse_args()
    codex = options.target == "codex"
    home = CODEX if codex else Path.home() / ".claude"
    extension = "toml" if codex else "md"
    entries = [ROOT / f"agents/project-finance-expert.{extension}"]
    names = ["client-feedback-tracker", "client-requirements-breakdown",
             "credible-price-research", "software-project-pricing", "project-pricing-docs"]
    if codex:
        names.append("project-finance-expert")
    entries.extend(ROOT / "skills" / name for name in names)
    for entry in entries:
        required = entry if entry == entries[0] else entry / "SKILL.md"
        if not required.is_file():
            print("Missing source:", required)
            return 1
    missing, different = [], []
    for src in entries:
        dst = home / src.relative_to(ROOT)
        if not os.path.lexists(dst):
            missing.append((src, dst))
            continue
        for f in ([src] if src.is_file() else src.rglob("*")):
            if not f.is_file() or "__pycache__" in f.parts:
                continue
            target = home / f.relative_to(ROOT)
            if not target.is_file() or target.read_bytes() != f.read_bytes():
                different.append(target)
    for path in different:
        print("Review missing or changed file:", path)
    if different or options.check:
        for _, dst in missing:
            print("Missing:", dst)
        if missing or different:
            return 1
    for src, dst in missing:
        dst.parent.mkdir(exist_ok=True, parents=True)
        if src.is_dir():
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        else:
            with src.open("rb") as original, dst.open("xb") as new:
                shutil.copyfileobj(original, new)
        print("Installed:", dst)
    print(f"Verified {len(entries)-1} skills and one role in {home}" if not missing else "Installation finished.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
