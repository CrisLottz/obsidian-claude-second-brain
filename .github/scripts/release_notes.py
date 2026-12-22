"""Write a version's release notes and title from CHANGELOG.md, for the release workflow. Stdlib only.

Usage:  python .github/scripts/release_notes.py <version> <out_dir>

<out_dir>/notes.md gets the version's section without its heading, and <out_dir>/title.txt gets
"obsidian-claude-second-brain <version>", plus the section's name when its heading has one after
" · " (`## [1.2.0] — 2026-12-22 · Structure rules`). The files are written, not printed, so no
console encoding touches the dashes and quotes. With no section for the version, or an empty one,
it fails: nothing is published without notes.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAME = "obsidian-claude-second-brain"


def main(argv):
    if len(argv) != 3:
        sys.exit("usage: python .github/scripts/release_notes.py <version> <out_dir>")
    version, out = argv[1], Path(argv[2])
    lines = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").splitlines()
    # "## [1.2.0] — date" or "## 1.2.0 — date": the version, then "]" or a space (1.2.1 is not 1.2.10).
    heads = (f"## [{version}]", f"## {version} ")
    start = next((i for i, line in enumerate(lines) if line.startswith(heads) or line == f"## {version}"), None)
    if start is None:
        sys.exit(f"CHANGELOG.md has no section for {version}: add \"## [{version}] — date\" before tagging.")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    notes = "\n".join(lines[start + 1:end]).strip()
    if not notes:
        sys.exit(f"The section for {version} in CHANGELOG.md is empty.")
    name = " · ".join(lines[start].split(" · ")[1:]).strip()

    out.mkdir(parents=True, exist_ok=True)
    (out / "notes.md").write_text(notes + "\n", encoding="utf-8")
    (out / "title.txt").write_text(f"{NAME} {version}" + (f" · {name}" if name else ""), encoding="utf-8")
    print(f"notes for {version}: {len(notes.splitlines())} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
