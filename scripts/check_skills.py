"""Checks for the text-stylizers skills: run before every commit and in CI.

    python3 scripts/check_skills.py

Exit code 1 if any check fails.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

# Things that must never ship in a public skill: local paths, platform-only
# tool paths, e-mail addresses, secrets that look like tokens.
FORBIDDEN = {
    "local user path": re.compile(r"/Users/|/home/[a-z]"),
    "claude.ai-only output path": re.compile(r"/mnt/user-data|present_files"),
    "e-mail address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "token-like string": re.compile(r"\b(?:sk|ghp|gho|xox[abp]|AKIA)[-_A-Za-z0-9]{16,}"),
}


def front_matter(text: str) -> dict[str, str]:
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    fields, key = {}, None
    for line in match.group(1).splitlines():
        top = re.match(r"([a-z_]+):\s*(.*)", line)
        if top:
            key = top.group(1)
            fields[key] = top.group(2).strip().strip('"')
        elif key:
            fields[key] += " " + line.strip()
    return {k: v.strip(" >|") for k, v in fields.items()}


def check_skill(skill_dir: Path) -> list[str]:
    path = skill_dir / "SKILL.md"
    if not path.is_file():
        return [f"{skill_dir.name}: no SKILL.md"]
    text = path.read_text()
    meta = front_matter(text)
    problems = []
    if meta.get("name") != skill_dir.name:
        problems.append(f"{skill_dir.name}: front matter name {meta.get('name')!r} != folder name")
    if len(meta.get("description", "")) < 50:
        problems.append(f"{skill_dir.name}: description missing or too short")
    for label, pattern in FORBIDDEN.items():
        for hit in pattern.findall(text):
            problems.append(f"{skill_dir.name}: {label}: {hit}")
    return problems


def check_manifests(names: set[str]) -> list[str]:
    problems = []
    files = {rel: ROOT / rel for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "README.md", "LICENSE")}
    missing = [rel for rel, path in files.items() if not path.is_file()]
    if missing:
        return [f"missing {rel}" for rel in missing]
    plugin = json.loads(files[".claude-plugin/plugin.json"].read_text())
    market = json.loads(files[".claude-plugin/marketplace.json"].read_text())
    if plugin.get("license") != "MIT":
        problems.append("plugin.json: license is not MIT")
    entries = {p["name"]: p for p in market.get("plugins", [])}
    if plugin.get("name") not in entries:
        problems.append("marketplace.json: plugin is not listed")
    readme = files["README.md"].read_text()
    for name in names:
        if f"skills/{name}" not in readme:
            problems.append(f"README.md: {name} is not described")
    return problems


def main() -> int:
    if not SKILLS.is_dir():
        print("FAIL no skills/ folder")
        return 1
    names = {p.name for p in SKILLS.iterdir() if p.is_dir()}
    problems = [p for name in sorted(names) for p in check_skill(SKILLS / name)]
    problems += check_manifests(names)
    for problem in problems:
        print(f"FAIL {problem}")
    print(f"{len(names)} skills, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
