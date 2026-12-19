"""Builds a public package from live skills: copy, empty every `## Your setup` section, refuse anything personal.

Every packaged SKILL.md ends with an empty `## Your setup` holding PLACEHOLDER: the place where each user's local
agent writes that user's own facts, so the rest of the skill stays universal.

Usage: python package_skills.py <package repo>
The repo holds `package_manifest.json`:
  {"skills": ["ordynator", ...],                 # folders under ~/.claude/skills, copied to <repo>/skills/<name>/
   "agents": ["ordynator-lane", ...],            # ~/.claude/agents/<name>.md -> <repo>/agents/<name>.md
   "files":  {"scripts/x.py": "hooks/x.py"}}     # <repo>/<key> <- ~/.claude/<value>
Generated folders (skills/, agents/ and each files folder) are replaced whole; README, LICENSE, .claude-plugin stay.
Personal words: ~/.claude/personal_words.txt (one regex per line, case-blind). Any hit in any packaged file, the
manifest included, fails the build with file:line, and nothing is left half-built (the build goes to a temp folder first).
Exit 0 and one line per folder when clean."""
import json, re, shutil, sys, tempfile
from pathlib import Path

HOME = Path.home() / ".claude"
SETUP = re.compile(r"^## Your setup\s*$")
PLACEHOLDER = (
    "Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,\n"
    "paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask\n"
    "the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.\n"
)
TEXT = {".md", ".py", ".mjs", ".js", ".json", ".txt", ".sh", ".bat", ".yml", ".yaml", ".toml"}


def die(msg):
    sys.exit(f"package_skills: {msg}")


def empty_setup(text, is_skill):
    """Replaces the body of each `## Your setup` section (up to the next `## ` heading or the end) with PLACEHOLDER;
    a SKILL.md without one gets it appended."""
    out, skipping, found = [], False, False
    for line in text.split("\n"):
        if SETUP.match(line):
            skipping = found = True
            out += [line] + PLACEHOLDER.rstrip("\n").split("\n") + [""]
            continue
        if skipping and line.startswith("## "):
            skipping = False
        if not skipping:
            out.append(line)
    text = "\n".join(out).rstrip("\n") + "\n"
    if is_skill and not found:
        text += "\n## Your setup\n" + PLACEHOLDER
    return text


def copy(src, dst):
    if not src.exists():
        die(f"missing source {src}")
    if src.is_dir():
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.bak*"))
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def main():
    if len(sys.argv) != 2:
        die("usage: python package_skills.py <package repo>")
    repo = Path(sys.argv[1]).resolve()
    manifest_path = repo / "package_manifest.json"
    if not manifest_path.exists():
        die(f"no package_manifest.json in {repo}")
    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    words_file = HOME / "personal_words.txt"
    if not words_file.exists():
        die(f"no {words_file}: without it nothing personal can be caught, so nothing is built")
    words = [w.strip() for w in words_file.read_text(encoding="utf-8").splitlines() if w.strip() and not w.startswith("#")]
    personal = re.compile("|".join(f"(?:{w})" for w in words), re.I)

    tmp = Path(tempfile.mkdtemp(prefix="package_skills_"))
    try:
        for s in m.get("skills", []):
            copy(HOME / "skills" / s, tmp / "skills" / s)
        for a in m.get("agents", []):
            copy(HOME / "agents" / f"{a}.md", tmp / "agents" / f"{a}.md")
        for dst, src in m.get("files", {}).items():
            copy(HOME / src, tmp / dst)

        hits = []
        for f in sorted(p for p in tmp.rglob("*") if p.is_file()):
            if f.suffix.lower() not in TEXT:
                continue
            raw = f.read_bytes().decode("utf-8")
            text = raw.replace("\r\n", "\n")
            if f.suffix == ".md":
                text = empty_setup(text, f.name == "SKILL.md" and f.parent.parent.name == "skills")
            f.write_bytes(text.encode("utf-8"))
            for n, line in enumerate(text.split("\n"), 1):
                if personal.search(line):
                    hits.append(f"{f.relative_to(tmp)}:{n}: {line.strip()[:120]}")
        for n, line in enumerate(manifest_path.read_text(encoding="utf-8").split("\n"), 1):
            if personal.search(line):
                hits.append(f"package_manifest.json:{n}: {line.strip()[:120]}")
        if hits:
            die(f"{len(hits)} personal lines, nothing written to {repo}:\n  " + "\n  ".join(hits))

        tops = {p.relative_to(tmp).parts[0] for p in tmp.rglob("*") if p.is_file()}
        for top in sorted(tops):
            target = repo / top
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(tmp / top, target)
            print(f"built {top}/ ({sum(1 for p in target.rglob('*') if p.is_file())} files)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
