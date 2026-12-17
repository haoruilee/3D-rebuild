#!/usr/bin/env python3
"""Manage 3D-rebuild built-in skills and fetch curated upstream 3D Agent Skills.

Examples:
  python3 tools/sync_upstream_skills.py --list
  python3 tools/sync_upstream_skills.py --install-core --target ~/.claude/skills
  python3 tools/sync_upstream_skills.py --fetch campus-simulator --target vendor/skills
  python3 tools/sync_upstream_skills.py --fetch blender-campus-3d --target vendor/skills
"""

from __future__ import annotations

import argparse
import io
import json
import pathlib
import shutil
import tarfile
import urllib.request
import zipfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "catalog" / "skills-registry.json"


def load_registry() -> dict:
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def cmd_list(reg: dict) -> None:
    print("=== Built-in Core 3D Reconstruction Skills (MIT, Ready Out-of-the-Box) ===")
    for s in reg["builtin_skills"]:
        print(f"  [Stage {s['stage']}] {s['id']:34s} | {', '.join(s['stack'])}")
        print(f"            {s['summary']}")
    print("\n=== Curated Upstream 3D / Blender / Three.js / Real2Sim Skills ===")
    for u in reg["upstream_skills"]:
        stars = "★" * int(u.get("recommended", 4))
        print(f"  - {u['id']:34s} | {u['license']:28s} | {stars} | {u['repo']}")


def cmd_install_core(reg: dict, target_dir: pathlib.Path, use_symlink: bool) -> None:
    target_dir.mkdir(parents=True, exist_ok=True)
    for s in reg["builtin_skills"]:
        src = REPO_ROOT / s["path"]
        dst = target_dir / s["id"]
        if dst.is_symlink() or dst.exists():
            if dst.is_symlink() or dst.is_file():
                dst.unlink()
            else:
                shutil.rmtree(dst)
        if use_symlink:
            dst.symlink_to(src)
            mode = "symlinked"
        else:
            shutil.copytree(src, dst)
            mode = "copied"
        print(f"  {mode:9s} {s['id']} -> {dst}")


def download_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "3D-rebuild-skill-sync/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def cmd_fetch_upstream(reg: dict, skill_id: str, target_dir: pathlib.Path) -> None:
    by_id = {u["id"]: u for u in reg["upstream_skills"]}
    if skill_id == "all-official-zips":
        targets = [u for u in reg["upstream_skills"] if u.get("official_zip")]
    elif skill_id in by_id:
        targets = [by_id[skill_id]]
    else:
        raise SystemExit(f"Unknown upstream skill id '{skill_id}'. Run --list to view available IDs.")

    target_dir.mkdir(parents=True, exist_ok=True)

    for item in targets:
        uid = item["id"]
        dest = target_dir / uid
        if dest.exists():
            shutil.rmtree(dest)

        if item.get("official_zip"):
            print(f"Fetching official ZIP for {uid}: {item['official_zip']} ...")
            raw = download_bytes(item["official_zip"])
            with zipfile.ZipFile(io.BytesIO(raw)) as zf:
                zf.extractall(dest)
            print(f"  Extracted -> {dest} (License: {item['license']})")
            continue

        repo = item["repo"]
        subpath = item.get("subpath", ".").strip("/")
        tar_url = f"https://codeload.github.com/{repo}/tar.gz/HEAD"
        print(f"Fetching GitHub archive for {uid} from {repo} ({subpath or 'root'}) ...")
        raw = download_bytes(tar_url)
        dest.mkdir(parents=True, exist_ok=True)
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tf:
            members = tf.getmembers()
            if not members:
                raise RuntimeError(f"Empty archive from {tar_url}")
            top_prefix = members[0].name.split("/")[0]
            want_prefix = f"{top_prefix}/{subpath}".rstrip("/") if subpath not in ("", ".") else top_prefix
            extracted = 0
            for m in members:
                if not m.isfile():
                    continue
                if m.name == want_prefix or m.name.startswith(want_prefix + "/"):
                    rel = m.name[len(want_prefix) :].lstrip("/")
                    if not rel or ".." in pathlib.PurePosixPath(rel).parts:
                        continue
                    out_file = dest / rel
                    out_file.parent.mkdir(parents=True, exist_ok=True)
                    fobj = tf.extractfile(m)
                    if fobj:
                        out_file.write_bytes(fobj.read())
                        extracted += 1
        print(f"  Extracted {extracted} files -> {dest} (License: {item['license']})")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", action="store_true", help="List built-in and upstream 3D reconstruction skills")
    parser.add_argument("--install-core", action="store_true", help="Install the 7 built-in skills to --target")
    parser.add_argument("--symlink", action="store_true", help="Use symlinks instead of copying for --install-core")
    parser.add_argument("--fetch", default=None, help="Fetch an upstream skill ID (or 'all-official-zips') to --target")
    parser.add_argument("--target", default="vendor/skills", help="Target directory for --install-core or --fetch")
    args = parser.parse_args()

    reg = load_registry()
    if args.list or (not args.install_core and not args.fetch):
        cmd_list(reg)
        return

    target_path = pathlib.Path(args.target).expanduser().resolve()
    if args.install_core:
        cmd_install_core(reg, target_path, args.symlink)
    if args.fetch:
        cmd_fetch_upstream(reg, args.fetch, target_path)


if __name__ == "__main__":
    main()
