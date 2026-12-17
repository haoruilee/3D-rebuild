#!/usr/bin/env python3
"""Validate a multi-shot 4K/2K cinematic shotlist JSON and check camera handoff continuity."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shotlist", required=True, help="Path to shotlist.json")
    args = parser.parse_args()

    data = json.loads(pathlib.Path(args.shotlist).read_text(encoding="utf-8"))
    fps = int(data.get("fps", 24))
    shots = data.get("shots") or []
    errors: list[str] = []

    if fps not in (24, 25, 30, 60):
        errors.append(f"Unusual frame rate fps={fps}; expected 24, 25, 30, or 60.")
    if not shots:
        errors.append("shotlist contains no shots.")

    total_frames = 0
    seen_ids: set[str] = set()
    for idx, s in enumerate(shots, start=1):
        sid = s.get("shot_id", f"shot_{idx:02d}")
        if sid in seen_ids:
            errors.append(f"Duplicate shot_id: {sid}")
        seen_ids.add(sid)

        start_f = s.get("frame_start")
        end_f = s.get("frame_end")
        if not isinstance(start_f, int) or not isinstance(end_f, int) or end_f < start_f:
            errors.append(f"Shot '{sid}' has invalid frame range [{start_f}, {end_f}].")
            continue
        total_frames += end_f - start_f + 1

        if s.get("is_freeroam_handoff"):
            handoff = s.get("handoff_pose") or {}
            for k in ("position_m", "look_target_m", "fov_deg"):
                if k not in handoff:
                    errors.append(f"Handoff shot '{sid}' missing handoff_pose.{k}.")

    if errors:
        print("SHOTLIST VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        raise SystemExit(1)

    duration_s = round(total_frames / fps, 2)
    print(f"OK: {len(shots)} shots | {total_frames} frames @ {fps} fps ({duration_s}s)")


if __name__ == "__main__":
    main()
