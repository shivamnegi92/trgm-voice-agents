"""Release integrity regression checks; temporary mutations never touch sources."""
from contextlib import redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("verify_release", ROOT / "scripts/verify_release.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ReleaseTests(unittest.TestCase):
    @unittest.skipUnless((ROOT / "corpus").exists(),
                         "Optional local-research archive is absent; frozen corpus checks not run")
    def test_release_manifest_matches(self):
        module.verify(ROOT)

    def framework_copy(self, directory):
        root = Path(directory)
        manifest = json.loads((ROOT / "release_manifest.json").read_text())
        for name in ["release_manifest.json", *manifest["sha256"]]:
            if name.startswith("corpus/"):
                continue
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, target)
        return root

    def test_framework_verifies_without_research_archive(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.framework_copy(directory)
            output = io.StringIO()
            with redirect_stdout(output):
                module.verify_framework(root)
            self.assertIn("3 framework checksums verified", output.getvalue())
            self.assertIn("corpus NOT verified", output.getvalue())
            self.assertFalse((root / "corpus").exists())

    def test_framework_rejects_corrupt_required_file_without_corpus(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.framework_copy(directory)
            (root / "CITATION.cff").write_text("changed")
            with self.assertRaisesRegex(ValueError, "checksum mismatch"):
                module.verify_framework(root)

    def test_framework_rejects_manifest_escape_even_for_optional_assets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.framework_copy(directory)
            manifest = json.loads((root / "release_manifest.json").read_text())
            manifest["sha256"]["corpus/../../outside"] = "not-a-checksum"
            (root / "release_manifest.json").write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "escapes repository"):
                module.verify_framework(root)

    def test_strict_archive_verification_requires_missing_research_assets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.framework_copy(directory)
            with self.assertRaisesRegex(ValueError, "Missing release asset: corpus/"):
                module.verify(root)

    def test_strict_archive_verification_rejects_supplied_corrupt_corpus(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.framework_copy(directory)
            (root / "corpus").mkdir()
            (root / "corpus/SEARCH_STRATEGY.md").write_text("corrupt")
            with self.assertRaisesRegex(ValueError, "checksum mismatch: corpus/"):
                module.verify(root)

    def test_historical_demo_links_use_the_frozen_archive(self):
        archive = 'https://github.com/shivamnegi92/trgm-voice-agents/blob/v1.2.0/corpus/leaderboard.md'
        for name in ('app.py', 'template.html', 'index.html'):
            with self.subTest(name=name):
                text = (ROOT / 'hf_space' / name).read_text()
                self.assertIn(archive, text)
                self.assertNotIn('/blob/main/corpus/', text)

    def test_local_research_directory_is_ignored(self):
        self.assertIn("/corpus/", (ROOT / ".gitignore").read_text().splitlines())

    def test_required_ci_checks_use_framework_mode(self):
        import yaml
        workflow = yaml.safe_load((ROOT / ".github/workflows/validate.yml").read_text())
        commands = "\n".join(step.get("run", "")
                             for step in workflow["jobs"]["validate"]["steps"])
        self.assertIn("scripts/verify_release.py --framework", commands)
        self.assertIn("unittest discover", commands)
        self.assertIn("from trg_eval.leaderboard import", commands)
        self.assertNotIn('open("corpus/', commands)
        self.assertNotIn("scripts/build_benchmark_map.py --check", commands)

    def test_isca_identifier_requires_matching_canonical_url(self):
        row = {"identifier": "isca:interspeech_2021/chen21n_interspeech",
               "url": "https://www.isca-archive.org/interspeech_2021/chen21n_interspeech.html"}
        module.validate_identifiers([row])
        with self.assertRaisesRegex(ValueError, "canonical URL"):
            module.validate_identifiers([{**row, "url": "https://example.com/paper"}])
        with self.assertRaisesRegex(ValueError, "Malformed ISCA"):
            module.validate_identifiers([{**row, "identifier": "isca:../../secret"}])
        with self.assertRaisesRegex(ValueError, "Unknown source"):
            module.validate_identifiers([{**row, "identifier": "unknown:paper"}])

    def test_changed_metadata_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.framework_copy(directory)
            manifest = json.loads((root / "release_manifest.json").read_text())
            first = root / next(iter(manifest["sha256"]))
            first.write_bytes(first.read_bytes() + b"\nchanged\n")
            with self.assertRaisesRegex(ValueError, "checksum mismatch"):
                module.verify(root)


if __name__ == "__main__":
    unittest.main()
