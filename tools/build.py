#!/usr/bin/env python3
"""Build distributable archives from the canonical instruction-only skill."""
from __future__ import annotations
import argparse
import hashlib
import io
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "social-intelligence"
DIST = ROOT / "dist"
REFERENCE_NAMES = ("brand", "strategy", "platforms", "creative", "engagement", "safety", "analytics", "templates")

def source_files() -> list[Path]:
    expected = [SKILL / "SKILL.md", SKILL / "agents" / "openai.yaml", SKILL / "LICENSE"]
    expected += [SKILL / "references" / f"{name}.md" for name in REFERENCE_NAMES]
    found = sorted(p for p in SKILL.rglob("*") if p.is_file() or p.is_symlink())
    if set(found) != set(expected) or any(p.is_symlink() for p in found):
        raise ValueError("Unexpected/missing skill files or symlinks")
    for path in found:
        path.read_text(encoding="utf-8")
    return found

def artifacts() -> dict[str, bytes]:
    files = source_files()
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for source in files:
            entry = zipfile.ZipInfo("social-intelligence/" + source.relative_to(SKILL).as_posix(), (2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    header = "# Social Intelligence — portable chat instructions\n\nAttach or paste this document and ask to follow it for the requested marketing task. All references are embedded below. No installation, API keys or social account access required. In the portable document, use the embedded sections matching referenced filenames; do not try to fetch local links.\n\n"
    main = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
    pieces = [header, main, "\n\n# Embedded references\n"]
    for name in REFERENCE_NAMES:
        pieces.append(f"\n\n---\n\n## Reference: {name}.md\n\n" + (SKILL / "references" / f"{name}.md").read_text(encoding="utf-8").strip())
    pieces.append("\n\n---\n\n" + (ROOT / "LICENSE").read_text(encoding="utf-8"))
    output = {"social-intelligence.zip": stream.getvalue(), "social-intelligence-portable.md": "".join(pieces).encode("utf-8")}
    output["SHA256SUMS"] = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in sorted(output.items())).encode("ascii")
    return output

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify existing outputs byte-for-byte without writing.")
    args = parser.parse_args()
    outputs = artifacts()
    if args.check:
        mismatch = [name for name, data in outputs.items() if not (DIST / name).is_file() or (DIST / name).read_bytes() != data]
        if mismatch:
            print("Stale or missing: " + ", ".join(mismatch))
            return 1
        print("All release artifacts match the canonical source.")
    else:
        DIST.mkdir(exist_ok=True)
        for name, data in outputs.items():
            (DIST / name).write_bytes(data)
        print("Built " + ", ".join(sorted(outputs)))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
