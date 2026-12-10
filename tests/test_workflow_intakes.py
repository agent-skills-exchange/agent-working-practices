"""Standalone recovery and packaging regressions for the two optional intakes."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('workflow_package_validator', ROOT / 'scripts/validate.py')
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class WorkflowIntakes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.copy = Path(self.tmp.name) / 'checkout'
        shutil.copytree(ROOT, self.copy, ignore=shutil.ignore_patterns('__pycache__', '.git'))

    def test_complete_source_closure(self):
        self.assertEqual([], validator.validate(self.copy))
        for name, relative in (
            ('saved-workflows', 'references/source-notes.md'),
            ('guarded-tool-workflows', 'setup.md'),
            ('guarded-tool-workflows', 'references/source-notes.md'),
            ('guarded-tool-workflows', 'scripts/guarded_file_pair.py'),
            ('guarded-tool-workflows', 'scripts/test_guarded_tool_workflows.py'),
        ):
            with self.subTest(name=name, relative=relative):
                path = self.copy / 'skills' / name / relative
                original = path.read_bytes()
                path.unlink()
                self.assertTrue(validator.validate(self.copy))
                path.write_bytes(original)

    def test_optional_activation_controls_required(self):
        for name in ('saved-workflows', 'guarded-tool-workflows'):
            with self.subTest(name=name):
                path = self.copy / 'skills' / name / 'SKILL.md'
                original = path.read_text()
                path.write_text(original.replace('disable-model-invocation: true\n', ''))
                self.assertTrue(any('activation' in x for x in validator.validate(self.copy)))
                path.write_text(original)

    def test_linux_comparison_contract_cannot_claim_windows(self):
        path = self.copy / 'skills/guarded-tool-workflows/dependencies.json'
        data = json.loads(path.read_text())
        data['platforms'][1]['os'] = 'windows'
        path.write_text(json.dumps(data))
        self.assertTrue(any('Linux only' in x for x in validator.validate(self.copy)))

    def test_missing_python_declaration_denied(self):
        path = self.copy / 'skills/guarded-tool-workflows/dependencies.json'
        data = json.loads(path.read_text())
        data['software'] = []
        path.write_text(json.dumps(data))
        self.assertTrue(any('Linux/Python runtime' in x for x in validator.validate(self.copy)))

    def test_extra_executable_is_not_implicitly_admitted(self):
        path = self.copy / 'skills/guarded-tool-workflows/scripts/unreviewed.py'
        path.write_text('raise RuntimeError("unexpected")\n')
        self.assertTrue(any('undeclared non-guidance' in x for x in validator.validate(self.copy)))

    def test_missing_procfs_declaration_denied(self):
        path = self.copy / 'skills/guarded-tool-workflows/dependencies.json'
        data = json.loads(path.read_text())
        data['software'] = data['software'][:1]
        path.write_text(json.dumps(data))
        self.assertTrue(any('procfs' in x for x in validator.validate(self.copy)))

    def test_guarded_helper_is_recoverable_without_private_harness(self):
        target = Path(self.tmp.name) / 'standalone-guarded'
        shutil.copytree(ROOT / 'skills/guarded-tool-workflows', target)
        result = subprocess.run(
            [sys.executable, '-I', '-B', str(target / 'scripts/test_guarded_tool_workflows.py')],
            cwd=self.tmp.name, env={'PATH': os.defpath, 'HOME': self.tmp.name},
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn('Ran 26 tests', result.stderr)
        self.assertFalse(any(target.rglob('*.pyc')))

    def test_saved_workflows_has_no_executable_dependencies(self):
        package = self.copy / 'skills/saved-workflows'
        manifest = json.loads((package / 'dependencies.json').read_text())
        for field in ('software', 'skills', 'network', 'credentials', 'hosts'):
            self.assertEqual([], manifest[field])
        self.assertFalse((package / 'scripts').exists())


if __name__ == '__main__':
    unittest.main()
