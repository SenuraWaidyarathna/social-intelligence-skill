#!/usr/bin/env python3
"""Build distributable archives from the canonical instruction-only skill."""
from __future__ import annotations
import argparse
import hashlib
import io
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "social-intelligence"
REFERENCE_NAMES = ("brand", "strategy", "platforms", "creative", "engagement", "safety", "analytics", "templates")

def package_version() -> str:
    source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    versions = re.findall(r"(?m)^\*\*Package version:\*\* (v[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?)$", source)
    if len(versions) != 1:
        raise ValueError("SKILL.md must declare one package version in its Markdown body")
    return versions[0]

def distribution_dir() -> Path:
    return ROOT / "build" / package_version()

def source_files() -> list[Path]:
    expected = [SKILL / "SKILL.md", SKILL / "agents" / "openai.yaml", SKILL / "LICENSE"]
    expected += [SKILL / "references" / f"{name}.md" for name in REFERENCE_NAMES]
    found = sorted(
        (p for p in SKILL.rglob("*") if p.is_file() or p.is_symlink()),
        key=lambda path: path.relative_to(SKILL).as_posix(),
    )
    if set(found) != set(expected) or any(p.is_symlink() for p in found):
        raise ValueError("Unexpected/missing skill files or symlinks")
    for path in found:
        path.read_text(encoding="utf-8")
    return found

def artifacts() -> dict[str, bytes]:
    files = source_files()
    stream = io.BytesIO()
    # Store the small instruction files directly to avoid compressor-version drift.
    with zipfile.ZipFile(stream, "w") as archive:
        for source in files:
            entry = zipfile.ZipInfo("social-intelligence/" + source.relative_to(SKILL).as_posix(), (2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, source.read_bytes())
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
    parser.add_argument("--version", action="version", version=package_version())
    parser.add_argument("--check", action="store_true", help="Verify existing outputs byte-for-byte without writing.")
    args = parser.parse_args()
    dist = distribution_dir()
    outputs = artifacts()
    if args.check:
        mismatch = [name for name, data in outputs.items() if not (dist / name).is_file() or (dist / name).read_bytes() != data]
        if mismatch:
            print("Stale or missing: " + ", ".join(mismatch))
            return 1
        print("All release artifacts match the canonical source.")
    else:
        dist.mkdir(parents=True, exist_ok=True)
        for name, data in outputs.items():
            (dist / name).write_bytes(data)
        print("Built " + ", ".join(sorted(outputs)))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
