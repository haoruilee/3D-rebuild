#!/usr/bin/env python3
"""Validate built-in & vendored SKILL.md files, upstream licenses, JSON files, Python syntax, and authored Markdown links."""

from __future__ import annotations

import ast
import json
import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_frontmatter(skill_md: pathlib.Path, strict_folder_match: bool = True) -> list[str]:
    errs: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if strict_folder_match and len(lines) > 500:
        errs.append(f"{skill_md}: exceeds 500 lines ({len(lines)})")
    if not text.startswith("---"):
        errs.append(f"{skill_md}: missing YAML frontmatter opening '---'")
        return errs
    end_idx = text.find("\n---", 3)
    if end_idx == -1:
        errs.append(f"{skill_md}: missing YAML frontmatter closing '---'")
        return errs
    fm = text[3:end_idx]
    name_m = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
    desc_m = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
    if not name_m:
        errs.append(f"{skill_md}: missing 'name:' in frontmatter")
    elif strict_folder_match:
        val = name_m.group(1).strip().strip('"').strip("'")
        if val != skill_md.parent.name:
            errs.append(f"{skill_md}: frontmatter name '{val}' != folder '{skill_md.parent.name}'")
    if not desc_m:
        errs.append(f"{skill_md}: missing 'description:' in frontmatter")
    return errs


def check_markdown_links(md_path: pathlib.Path) -> list[str]:
    errs: list[str] = []
    text = md_path.read_text(encoding="utf-8")
    stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    for raw_target in MD_LINK_RE.findall(stripped):
        target = raw_target.strip().split()[0]
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        rel_part = target.split("#")[0].split("?")[0]
        if not rel_part:
            continue
        resolved = (md_path.parent / rel_part).resolve()
        if not resolved.exists():
            errs.append(f"{md_path.relative_to(REPO_ROOT)}: broken local link '{raw_target}'")
    return errs


def main() -> None:
    errors: list[str] = []

    # 1. Check all 7 built-in core skills strictly
    skill_dirs = sorted(p for p in (REPO_ROOT / "skills").iterdir() if p.is_dir())
    if len(skill_dirs) < 7:
        errors.append(f"Expected >= 7 skills under skills/, found {len(skill_dirs)}")

    for sdir in skill_dirs:
        smd = sdir / "SKILL.md"
        oyaml = sdir / "agents" / "openai.yaml"
        if not smd.exists():
            errors.append(f"Missing {smd}")
        else:
            errors.extend(check_frontmatter(smd, strict_folder_match=True))
        if not oyaml.exists():
            errors.append(f"Missing {oyaml}")
        else:
            otxt = oyaml.read_text(encoding="utf-8")
            for key in ("display_name:", "short_description:", "default_prompt:"):
                if key not in otxt:
                    errors.append(f"{oyaml}: missing '{key}'")

    # 2. Check all vendored upstream skill packs & licenses
    upstream_root = REPO_ROOT / "upstream-skills"
    upstream_skill_mds: list[pathlib.Path] = []
    if upstream_root.exists():
        for pack in sorted(p for p in upstream_root.iterdir() if p.is_dir()):
            lics = [p for p in pack.iterdir() if "LICENSE" in p.name.upper()]
            if not lics:
                errors.append(f"Upstream pack '{pack.name}' missing preserved LICENSE file")
            for smd in pack.rglob("SKILL.md"):
                upstream_skill_mds.append(smd)
                errors.extend(check_frontmatter(smd, strict_folder_match=False))

    # 3. Check all JSON files across entire repo
    json_files = [p for p in REPO_ROOT.rglob("*.json") if ".git" not in p.parts and "vendor" not in p.parts]
    for jf in json_files:
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{jf.relative_to(REPO_ROOT)}: invalid JSON ({exc})")

    # 4. Check Python syntax for all .py scripts across entire repo
    py_files = [p for p in REPO_ROOT.rglob("*.py") if ".git" not in p.parts and "vendor" not in p.parts]
    for pf in py_files:
        try:
            ast.parse(pf.read_text(encoding="utf-8"), filename=str(pf))
        except SyntaxError as exc:
            errors.append(f"{pf.relative_to(REPO_ROOT)}: Python syntax error ({exc})")

    # 5. Check local Markdown links in all authored documentation and core skills
    authored_mds = [
        REPO_ROOT / "README.md",
        REPO_ROOT / "THIRD_PARTY_NOTICES.md",
        REPO_ROOT / "upstream-skills" / "README.md",
        REPO_ROOT / "starter-kits" / "README.md",
    ]
    authored_mds.extend((REPO_ROOT / "docs").glob("*.md"))
    authored_mds.extend((REPO_ROOT / "prompts").glob("*.md"))
    authored_mds.extend((REPO_ROOT / "skills").rglob("*.md"))

    for mf in authored_mds:
        if mf.exists():
            errors.extend(check_markdown_links(mf))

    if errors:
        print("REPOSITORY VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        raise SystemExit(1)

    print(
        f"VALIDATION PASSED: {len(skill_dirs)} core skills + {len(upstream_skill_mds)} vendored upstream skills "
        f"({len(skill_dirs) + len(upstream_skill_mds)} total SKILL.md), {len(py_files)} Python scripts, "
        f"{len(json_files)} JSON files, and {len(authored_mds)} authored Markdown docs verified."
    )


if __name__ == "__main__":
    main()
