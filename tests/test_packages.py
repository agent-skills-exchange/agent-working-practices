"""Packaging regressions, including a clean temporary copy of every skill."""
import importlib.util
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('package_validator', ROOT / 'scripts/validate.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class Packages(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.copy = Path(self.tmp.name) / 'checkout'
        shutil.copytree(ROOT, self.copy, ignore=shutil.ignore_patterns('__pycache__', '.git'))

    def test_clean_checkout(self):
        self.assertEqual([], validator.validate(self.copy))

    def test_missing_reference_is_denied(self):
        (self.copy / 'skills/shoshin-known-unknowns/reference.md').unlink()
        self.assertTrue(any('missing linked file' in x for x in validator.validate(self.copy)))

    def test_symlink_dependency_is_denied(self):
        target = self.copy / 'skills/muda-jidoka/reference.md'
        target.unlink()
        target.symlink_to(ROOT / 'skills/muda-jidoka/reference.md')
        self.assertTrue(any('symlink' in x for x in validator.validate(self.copy)))

    def test_cross_package_required_link_is_denied(self):
        path = self.copy / 'skills/muda-jidoka/SKILL.md'
        path.write_text(path.read_text() + '\n[Other](../poka-yoke/SKILL.md)\n')
        self.assertTrue(any('escapes package' in x for x in validator.validate(self.copy)))

    def test_private_source_marker_is_denied(self):
        path = self.copy / 'skills/muda-jidoka/reference.md'
        path.write_text(path.read_text() + '\n/home/example/private-helper\n')
        self.assertTrue(any('private-source marker' in x for x in validator.validate(self.copy)))

    def test_missing_dependency_manifest_is_denied(self):
        (self.copy / 'skills/muda-jidoka/dependencies.json').unlink()
        self.assertTrue(any('invalid dependency manifest' in x for x in validator.validate(self.copy)))

    def test_undeclared_external_dependency_is_denied(self):
        import json
        path = self.copy / 'skills/muda-jidoka/dependencies.json'
        data = json.loads(path.read_text())
        data['skills'] = [{'id': 'unreviewed'}]
        path.write_text(json.dumps(data))
        self.assertTrue(any('reviewed immutable pins' in x for x in validator.validate(self.copy)))

    def test_each_package_is_portable(self):
        for name in validator.NAMES:
            target = Path(self.tmp.name) / 'independent' / name
            shutil.copytree(ROOT / 'skills' / name, target)
            self.assertTrue((target / 'SKILL.md').is_file())
            for path in target.glob('*.md'):
                for link in validator.LINK.findall(path.read_text()):
                    if not link.startswith(('https://', 'http://', '#')):
                        resolved = (path.parent / link.split('#', 1)[0]).resolve()
                        self.assertTrue(resolved.is_relative_to(target.resolve()))
                        self.assertTrue(resolved.is_file())


if __name__ == '__main__':
    unittest.main()
