"""Copy the tutor skills from skills/ to where Codex and Claude read them.

skills/ is the one place to edit a skill. The copies are generated: this script
replaces .agents/skills/ (Codex) and .claude/skills/ (Claude Code) with skills/.
Checked against the docs on 2026-12-23:
  Codex:       https://learn.chatgpt.com/docs/build-skills  ($REPO_ROOT/.agents/skills)
  Claude Code: https://code.claude.com/docs/en/skills       (.claude/skills/<name>/SKILL.md)

After editing a skill:  uv run python scripts/sync_skills.py
Check without changing: uv run python scripts/sync_skills.py --check
(exits 1 if a copy differs from skills/; the fresh-copy check runs it)
"""

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "skills"
COPIES = [ROOT / ".agents" / "skills", ROOT / ".claude" / "skills"]


def contents(folder: Path) -> dict[str, bytes]:
    """Every file under folder, by its path relative to folder."""
    if not folder.is_dir():
        return {}
    return {
        p.relative_to(folder).as_posix(): p.read_bytes()
        for p in folder.rglob("*")
        if p.is_file()
    }


def main(args: list[str]) -> int:
    if args not in ([], ["--check"]):
        print(__doc__)
        return 2
    check = args == ["--check"]

    source = contents(SOURCE)
    if not source:
        print(f"No skills found in {SOURCE}")
        return 1

    stale = [copy for copy in COPIES if contents(copy) != source]
    for copy in stale:
        name = copy.relative_to(ROOT).as_posix()
        if check:
            print(f"DIFFERS  {name}/ is not a copy of skills/")
        else:
            shutil.rmtree(copy, ignore_errors=True)
            shutil.copytree(SOURCE, copy)
            print(f"COPIED   skills/ -> {name}/")

    if check and stale:
        print("Edit skills/ only, then run: uv run python scripts/sync_skills.py")
        return 1
    if not stale:
        print(f"OK       {len(COPIES)} copies match skills/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
