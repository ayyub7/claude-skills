#!/usr/bin/env python3
"""Zip every skill folder into dist/<skill>.zip for upload in Claude (Settings -> Capabilities -> Skills).
Run: python3 scripts/package_skills.py
"""
import pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)
for skill in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")):
    folder = skill.parent
    out = DIST / f"{folder.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(folder.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, pathlib.Path(folder.name) / f.relative_to(folder))
    print("packed", out.relative_to(ROOT))
