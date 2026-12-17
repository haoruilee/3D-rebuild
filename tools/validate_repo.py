#!/usr/bin/env python3
"""Validate all SKILL.md frontmatter, JSON files, Python syntax, and local Markdown links."""

from __future__ import annotations

import ast
import json
import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_frontmatter(skill_md: pathlib.Path) -> list[str]:
    errs: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > 500:
        errs.append(f"{skill_md}: exceeds 500 lines ({len(lines)})")
    if not text.startswith("---\n"):
        errs.append(f"{skill_md}: missing YAML frontmatter opening '---'")
        return errs
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        errs.append(f"{skill_md}: missing YAML frontmatter closing '---'")
        return errs
    fm = text[4:end_idx]
    name_m = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
    desc_m = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
    if not name_m:
        errs.append(f"{skill_md}: missing 'name:' in frontmatter")
    else:
        val = name_m.group(1).strip().strip('"').strip("'")
        if val != skill_md.parent.name:
            errs.append(f"{skill_md}: frontmatter name '{val}' != folder '{skill_md.parent.name}'")
    if not desc_m or len(desc_m.group(1).strip()) < 20:
        errs.append(f"{skill_md}: missing or too-short 'description:'")
    return errs


def check_markdown_links(md_path: pathlib.Path) -> list[str]:
    errs: list[str] = []
    text = md_path.read_text(encoding="utf-8")
    # Strip fenced code blocks before link extraction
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

    # 1. Check all built-in skills
    skill_dirs = sorted((REPO_ROOT / "skills").iterdir())
    if len(skill_dirs) < 7:
        errors.append(f"Expected >= 7 skills under skills/, found {len(skill_dirs)}")

    for sdir in skill_dirs:
        if not sdir.is_dir():
            continue
        smd = sdir / "SKILL.md"
        oyaml = sdir / "agents" / "openai.yaml"
        if not smd.exists():
            errors.append(f"Missing {smd}")
        else:
            errors.extend(check_frontmatter(smd))
        if not oyaml.exists():
            errors.append(f"Missing {oyaml}")
        else:
            otxt = oyaml.read_text(encoding="utf-8")
            for key in ("display_name:", "short_description:", "default_prompt:"):
                if key not in otxt:
                    errors.append(f"{oyaml}: missing '{key}'")

    # 2. Check all JSON files
    json_files = [p for p in REPO_ROOT.rglob("*.json") if ".git" not in p.parts and "vendor" not in p.parts]
    for jf in json_files:
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{jf.relative_to(REPO_ROOT)}: invalid JSON ({exc})")

    # 3. Check Python syntax for all .py scripts
    py_files = [p for p in REPO_ROOT.rglob("*.py") if ".git" not in p.parts and "vendor" not in p.parts]
    for pf in py_files:
        try:
            ast.parse(pf.read_text(encoding="utf-8"), filename=str(pf))
        except SyntaxError as exc:
            errors.append(f"{pf.relative_to(REPO_ROOT)}: Python syntax error ({exc})")

    # 4. Check local Markdown links
    md_files = [p for p in REPO_ROOT.rglob("*.md") if ".git" not in p.parts and "vendor" not in p.parts]
    for mf in md_files:
        errors.extend(check_markdown_links(mf))

    if errors:
        print("REPOSITORY VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        raise SystemExit(1)

    print(
        f"VALIDATION PASSED: {len(skill_dirs)} skills, {len(py_files)} Python scripts, "
        f"{len(json_files)} JSON files, {len(md_files)} Markdown documents verified."
    )


if __name__ == "__main__":
    main()
