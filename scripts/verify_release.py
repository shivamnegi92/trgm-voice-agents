#!/usr/bin/env python3
"""Check frozen release assets; --framework checks only required framework assets."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parents[1]


def validate_identifiers(rows):
    """Recognize source IDs; ISCA records must resolve to their canonical host."""
    for row in rows:
        identifier = row["identifier"]
        if identifier.startswith("isca:"):
            slug = identifier.removeprefix("isca:")
            if not re.fullmatch(r"[a-zA-Z0-9_]+/[a-zA-Z0-9_]+", slug):
                raise ValueError("Malformed ISCA identifier")
            if row["url"] != f"https://www.isca-archive.org/{slug}.html":
                raise ValueError("ISCA identifier and canonical URL disagree")
        elif not identifier.startswith(("arXiv:", "doi:", "aclanthology:")):
            raise ValueError(f"Unknown source identifier: {identifier}")


def verify_checksums(root, manifest, *, framework=False):
    checked = 0
    for name, expected in manifest["sha256"].items():
        path = root / name
        if path.resolve().is_relative_to(root.resolve()) is False:
            raise ValueError("Manifest path escapes repository")
        if framework and name.startswith("corpus/"):
            continue
        if not path.is_file():
            raise ValueError(f"Missing release asset: {name}; restore required assets for this verification mode")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Release checksum mismatch: {name}")
        checked += 1
    return checked


def verify_versions(root, manifest):
    version = manifest["version"]
    citation = yaml.safe_load((root / "CITATION.cff").read_text())
    if str(citation["version"]) != version:
        raise ValueError("Citation and manifest versions disagree")
    package = (root / "pyproject.toml").read_text()
    module = (root / "trg_eval/__init__.py").read_text()
    if f'version = "{version}"' not in package or f'__version__ = "{version}"' not in module:
        raise ValueError("Package versions disagree")


def verify_framework(root=ROOT):
    """Verify required files, without claiming that absent research assets passed."""
    manifest = json.loads((root / "release_manifest.json").read_text())
    checked = verify_checksums(root, manifest, framework=True)
    verify_versions(root, manifest)
    print(f"Framework v{manifest['version']}: {checked} framework checksums verified; "
          "optional frozen corpus NOT verified (run without --framework to verify the full archive)")


def verify(root=ROOT):
    """Strict frozen-release check: every manifest asset is mandatory."""
    manifest = json.loads((root / "release_manifest.json").read_text())
    version = manifest["version"]
    verify_checksums(root, manifest)
    verify_versions(root, manifest)
    rows = list(csv.DictReader(io.StringIO((root / "corpus/voice_agent_corpus.csv").read_text())))
    if rows != json.loads((root / "corpus/voice_agent_corpus.json").read_text()):
        raise ValueError("CSV/JSON mismatch")
    validate_identifiers(rows)
    roles = Counter(row["corpus_role"] for row in rows)
    if len(rows) != manifest["corpus"]["total"] or dict(roles) != manifest["corpus"]["roles"]:
        raise ValueError("Manifest corpus totals disagree")
    for field in ("paper_id", "pdf_sha256"):
        if len({row[field] for row in rows}) != len(rows):
            raise ValueError(f"Duplicate {field}")
    for name, field in (("licence_audit.csv", "paper_id"),):
        associated = list(csv.DictReader(io.StringIO((root / "corpus" / name).read_text())))
        if {row[field] for row in associated} != {row["paper_id"] for row in rows}:
            raise ValueError(f"Incomplete associated metadata: {name}")
    grants = sum(row["redistributable"] == "true" for row in rows)
    if grants != manifest["corpus"]["paper_scoped_grants"]:
        raise ValueError("Licence totals disagree")
    if not re.search(str(manifest["corpus"]["total"]), (root / "README.md").read_text()):
        raise ValueError("README corpus total missing")
    print(f"Release v{version}: {len(rows)} records; {len(manifest['sha256'])} checksums verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--framework", action="store_true",
                        help="verify required framework assets only, not the frozen research archive")
    args = parser.parse_args()
    try:
        (verify_framework if args.framework else verify)()
    except ValueError as exc:
        parser.exit(1, f"error: {exc}\n")
