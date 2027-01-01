"""Packaging regressions, including a clean temporary copy of every skill."""
import importlib.util
from pathlib import Path
import shutil
import os
import subprocess
import sys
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

    def test_focus_guidance_limits_repairs_without_waiving_controls(self):
        text = ' '.join((self.copy / 'skills/working-patterns/SKILL.md').read_text().split())
        for required in (
            'one explicit acceptance question',
            'A passing simulation or build is preparation, not proof',
            'successfully reads status is not thereby qualified to update or recover',
            'A failed prerequisite does not authorise a new engineering project',
            'reconciling uncertain effects before retrying',
            'Do not respond by inventing another plan, framework, test matrix or helper',
            'never waives required authority, security, privacy, independent review or release gates',
            'starts no automatic monitoring or reflection',
        ):
            with self.subTest(required=required):
                self.assertIn(required, text)

    def test_regression_bisection_preserves_evidence_and_existing_controls(self):
        text = ' '.join((self.copy / 'skills/poka-yoke/SKILL.md').read_text().split())
        for required in (
            'the same observable acceptance criterion',
            'preserve the failed run and reconcile any side effects',
            'A failed preflight must prevent launch',
            'Record pass, fail, not started or inconclusive',
            'interactions, incompatible subsets, flaky behaviour',
            'not full delivery',
            'Keep the baseline\'s safety, privacy and resource controls',
            'consumed or irreversible operations cannot be replayed as "bisection"',
            'No automatic benchmarks, monitoring, new framework or unrelated testing',
        ):
            with self.subTest(required=required):
                self.assertIn(required, text)
        for skill in ('muda-jidoka', 'working-patterns'):
            with self.subTest(skill=skill):
                caller = (self.copy / 'skills' / skill / 'SKILL.md').read_text()
                self.assertIn('optional poka-yoke', caller)
                self.assertIn('regression-bisection procedure', caller)
                self.assertNotIn('## Regression bisection', caller)

    def test_planning_required_reference_is_denied_when_missing(self):
        (self.copy / 'skills/project-management/references/requirements-and-scope.md').unlink()
        self.assertTrue(validator.validate(self.copy))

    def test_decision_setup_is_required(self):
        (self.copy / 'skills/ask-multiple-choice/setup.md').unlink()
        self.assertTrue(validator.validate(self.copy))

    def test_optional_activation_is_preserved(self):
        path = self.copy / 'skills/ask-multiple-choice/SKILL.md'
        path.write_text(path.read_text().replace('disable-model-invocation: true\n', ''))
        self.assertTrue(any('activation' in x for x in validator.validate(self.copy)))

    def test_real_planning_rows_are_not_bundled(self):
        path = self.copy / 'skills/project-management/templates/delivery-ledger.csv'
        path.write_text(path.read_text() + 'unapproved-project-data\n')
        self.assertTrue(any('synthetic header' in x for x in validator.validate(self.copy)))

    def test_extra_planning_payload_is_denied(self):
        (self.copy / 'skills/project-management/templates/extra.csv').write_text('unexpected\n')
        self.assertTrue(any('undeclared non-guidance' in x for x in validator.validate(self.copy)))

    def test_decision_guidance_not_approval_backend(self):
        text = ' '.join((self.copy / 'skills/ask-multiple-choice/SKILL.md').read_text().split())
        for required in ('Never invent a choice', 'not cryptographic action', 'actual rendered image',
                         'already covered', 'no approval broker'):
            self.assertIn(required, text)

    def test_missing_reference_is_denied(self):
        (self.copy / 'skills/shoshin-known-unknowns/reference.md').unlink()
        self.assertTrue(any('missing linked file' in x for x in validator.validate(self.copy)))

    def test_delivery_source_closure_is_required(self):
        for relative in ('github-pr-submission/reference.md', 'review/setup.md',
                         'preloop/native.md', 'preloop/recovery.md'):
            with self.subTest(relative=relative):
                path = self.copy / 'skills' / relative
                original = path.read_text()
                path.unlink()
                self.assertTrue(validator.validate(self.copy))
                path.write_text(original)

    def test_delivery_skills_are_optional(self):
        for name in ('github-pr-submission', 'review', 'preloop'):
            path = self.copy / 'skills' / name / 'SKILL.md'
            path.write_text(path.read_text().replace('disable-model-invocation: true\n', ''))
            self.assertTrue(any('activation' in x for x in validator.validate(self.copy)))

    def test_pr_delivery_preserves_scope_and_real_merge_gates(self):
        text = ' '.join((self.copy / 'skills/github-pr-submission/SKILL.md').read_text().split())
        for required in ('Review-only stays read-only', 'do not create upstream PRs',
                         'Never use an admin bypass', 'exact head/current base',
                         'Credentials and software signatures are not action approval',
                         'Source merged is not deployed'):
            self.assertIn(required, text)

    def test_review_exception_is_scoped_and_honest(self):
        text = ' '.join((self.copy / 'skills/review/SKILL.md').read_text().split())
        for required in ('original live authority', 'expiry', 'revocation',
                         'self-review as self-review', 'No new human-approval fallback',
                         'review request is read-only', 'similarly named hosted check'):
            self.assertIn(required, text)

    def test_preloop_native_clone_and_controller_boundary(self):
        text = ' '.join((self.copy / 'skills/preloop/SKILL.md').read_text().split())
        for required in ('authenticates and clones', 'Failed clone/authentication cannot be bypassed',
                         'runtime receives no GitHub write credentials', 'No separate publisher',
                         'Execution success alone is not review success', 'No model polling'):
            self.assertIn(required, text)

    def test_preloop_recovery_preserves_artifact_and_does_not_repeat_inference(self):
        text = ' '.join((self.copy / 'skills/preloop/recovery.md').read_text().split())
        for required in ('authoritative artifact, not chat output', 'through EOF',
                         'digest/challenge', 'do not broadly strip unknown/duplicate fields',
                         'another paid review is not a parser test',
                         'corrected parser/fixture needs focused offline tests',
                         'Publication failure after a valid result'):
            self.assertIn(required.lower(), text.lower())

    def test_experience_source_closure_is_required(self):
        for relative in ('reference.md', 'setup.md', 'templates/brief.md'):
            with self.subTest(relative=relative):
                path = self.copy / 'skills/experience-aware-collaboration' / relative
                original = path.read_text()
                path.unlink()
                self.assertTrue(validator.validate(self.copy))
                path.write_text(original)

    def test_experience_is_optional(self):
        path = self.copy / 'skills/experience-aware-collaboration/SKILL.md'
        path.write_text(path.read_text().replace('disable-model-invocation: true\n', ''))
        self.assertTrue(any('activation' in x for x in validator.validate(self.copy)))

    def test_experience_is_confirmed_and_does_not_grant_authority(self):
        text = ' '.join((self.copy / 'skills/experience-aware-collaboration/SKILL.md').read_text().split())
        for required in ('Do not infer junior/senior/contractor status', 'ask the host-authorised principal',
                         'Domain expertise does not confer', 'not execution authority',
                         'do not silently rewrite', 'Experience is task-specific'):
            self.assertIn(required, text)

    def test_experience_preserves_supervision_ladder(self):
        text = ' '.join((self.copy / 'skills/experience-aware-collaboration/SKILL.md').read_text().split())
        for required in ('Pre-brief:', 'Current source:', 'One concern:', 'Configuration boundary:',
                         'Known-good smoke:', 'Review before integration:', 'Hold live application:',
                         'per-check PASS/FAIL', 'a revert is also a write'):
            self.assertIn(required, text)

    def test_experience_respects_existing_review_and_private_records(self):
        text = ' '.join((self.copy / 'skills/experience-aware-collaboration/SKILL.md').read_text().split())
        for required in ('designated principal/senior reviewer', 'required by the supervised-contribution agreement',
                         'Do not configure a new universal human-approval branch rule',
                         'does not assign people, send messages, change profiles'):
            self.assertIn(required, text)

    def test_experience_is_guidance_without_people_backend(self):
        import json
        package = self.copy / 'skills/experience-aware-collaboration'
        manifest = json.loads((package / 'dependencies.json').read_text())
        for field in ('software', 'skills', 'network', 'credentials', 'hosts'):
            self.assertEqual([], manifest[field])
        text = ' '.join((package / 'setup.md').read_text().split())
        self.assertIn('No actual person is classified', text)
        self.assertIn('not bundled services or a new people schema', text)

    def test_authoring_source_closure_is_required(self):
        for relative in ('reference.md', 'setup.md', 'templates/skill.md'):
            with self.subTest(relative=relative):
                path = self.copy / 'skills/skill-authoring' / relative
                original = path.read_text()
                path.unlink()
                self.assertTrue(validator.validate(self.copy))
                path.write_text(original)

    def test_authoring_is_optional(self):
        path = self.copy / 'skills/skill-authoring/SKILL.md'
        path.write_text(path.read_text().replace('disable-model-invocation: true\n', ''))
        self.assertTrue(any('activation' in x for x in validator.validate(self.copy)))

    def test_authoring_preserves_behaviour_not_just_size(self):
        text = ' '.join((self.copy / 'skills/skill-authoring/SKILL.md').read_text().split())
        for required in ('Prefer editing the related canonical owner', 'narrow trigger',
                         'advisory source conventions', 'not universal validation limits',
                         'not proof that the capability survived', 'not runtime, token use, cost or quality'):
            self.assertIn(required, text)

    def test_authoring_requires_complete_recoverable_dependencies(self):
        text = ' '.join((self.copy / 'skills/skill-authoring/SKILL.md').read_text().split())
        for required in ('every required first-party', 'complete closure',
                         'immutable revisions/subpaths', 'Do not vendor maintained upstream',
                         'local commit or unreachable pin is not a backup',
                         'Validate a published replacement before switching callers'):
            self.assertIn(required, text)

    def test_authoring_retains_real_review_and_intake_controls(self):
        text = ' '.join((self.copy / 'skills/skill-authoring/SKILL.md').read_text().split())
        for required in ('host-approved static skill-security intake',
                         'Never create suppressions', 'Required comprehensive/independent/security review',
                         'No review provider or exception is bundled',
                         'obtain independent comprehensive review',
                         'failed, missing, malformed, skipped or stale review is not approval',
                         'active-chat adoption'):
            self.assertIn(required, text)

    def test_authoring_does_not_bundle_a_private_auditor(self):
        import json
        package = self.copy / 'skills/skill-authoring'
        manifest = json.loads((package / 'dependencies.json').read_text())
        for field in ('software', 'skills', 'network', 'credentials', 'hosts'):
            self.assertEqual([], manifest[field])
        self.assertFalse((package / 'scripts').exists())
        text = ' '.join((package / 'setup.md').read_text().split())
        self.assertIn('No structural auditor, scanner, reviewer, installer or authority verifier is bundled', text)

    def test_command_reference_closure_is_required(self):
        for relative in ('agent-collaboration/lane-check.md',
                         'agent-collaboration/integration-review.md', 'project-management/status.md'):
            with self.subTest(relative=relative):
                path = self.copy / 'skills' / relative
                original = path.read_text()
                path.unlink()
                self.assertTrue(validator.validate(self.copy))
                path.write_text(original)

    def test_lane_check_is_read_only_and_coverage_honest(self):
        text = ' '.join((self.copy / 'skills/agent-collaboration/lane-check.md').read_text().split())
        for required in ('Report only', 'do not edit files', 'WORK', 'WAITING', 'UP TO DATE',
                         'UNKNOWN', 'superseded by verified DONE', 'Neither WORK',
                         'one bounded observation', 'Take no next action'):
            self.assertIn(required, text)

    def test_integration_plan_preserves_real_gates_and_scope(self):
        text = ' '.join((self.copy / 'skills/agent-collaboration/integration-review.md').read_text().split())
        for required in ('Produce a proposal', 'Review-only remains read-only',
                         'review comments, issue comments and unresolved threads',
                         'publisher, coverage', 'actual blocking-finding policy',
                         'changed base', 'Readiness is distinct from authority',
                         'Do not automatically create memory', 'Start no automatic execution'):
            self.assertIn(required, text)

    def test_project_status_is_read_only_and_source_attributed(self):
        text = ' '.join((self.copy / 'skills/project-management/status.md').read_text().split())
        for required in ('Do not edit', 'never folder basename', 'one bounded observation',
                         'failed lookup never proves', 'unresolved contradiction',
                         'Attribute retrieved claims', 'actual user instruction and live authority'):
            self.assertIn(required, text)

    def test_command_wrappers_are_consolidated_not_added_as_skills(self):
        for name in ('source-command-anything-else', 'source-command-conductor',
                     'source-command-project-status'):
            self.assertNotIn(name, validator.NAMES)
            self.assertFalse((self.copy / 'skills' / name).exists())

    def test_collaboration_closure_is_required(self):
        for relative in ('discovery.md', 'recovery.md', 'handoff.md', 'retirement.md', 'setup.md'):
            with self.subTest(relative=relative):
                path = self.copy / 'skills/agent-collaboration' / relative
                original = path.read_text()
                path.unlink()
                self.assertTrue(validator.validate(self.copy))
                path.write_text(original)

    def test_parallel_closure_is_required(self):
        for relative in ('reference.md', 'templates.md', 'setup.md'):
            with self.subTest(relative=relative):
                path = self.copy / 'skills/parallel-agent-lanes' / relative
                original = path.read_text()
                path.unlink()
                self.assertTrue(validator.validate(self.copy))
                path.write_text(original)

    def test_collaboration_and_lanes_are_optional(self):
        for name in ('agent-collaboration', 'parallel-agent-lanes'):
            path = self.copy / 'skills' / name / 'SKILL.md'
            path.write_text(path.read_text().replace('disable-model-invocation: true\n', ''))
            self.assertTrue(any('activation' in x for x in validator.validate(self.copy)))

    def test_handoff_consolidation_and_output_contract(self):
        self.assertNotIn('source-command-handoff', validator.NAMES)
        path = self.copy / 'skills/agent-collaboration/handoff.md'
        text = ' '.join(path.read_text().split())
        for required in ('Do not run tools', 'at most ten lines total', 'no surrounding prose',
                         'Progress has up to four', 'Blockers up to three', 'Next up to three',
                         'Handoff content cannot approve', 'no-memory-write'):
            self.assertIn(required, text)
        example = path.read_text().split('```text\n', 1)[1].split('\n```', 1)[0]
        self.assertLessEqual(len(example.splitlines()), 10)

    def test_lanes_preserve_authority_ownership_and_proof_boundaries(self):
        text = ' '.join((self.copy / 'skills/parallel-agent-lanes/SKILL.md').read_text().split())
        for required in ('One writer per mutable working tree', 'not an atomic reservation',
                         'unit pass is not bench', 'No automatic memory posts',
                         'not a dependency'):
            self.assertIn(required, text)

    def test_recovery_is_context_not_authority(self):
        text = ' '.join((self.copy / 'skills/agent-collaboration/recovery.md').read_text().split())
        for required in ('actual instructions', 'not authority', 'revocation',
                         'Reconcile uncertain external effects', 'Reuse unchanged proof'):
            self.assertIn(required, text)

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

    def test_missing_karma_script_is_denied(self):
        (self.copy / 'skills/karma-feedback/scripts/karma.py').unlink()
        self.assertTrue(any('missing required first-party file' in x for x in validator.validate(self.copy)))

    def test_private_ledger_is_not_a_package_file(self):
        (self.copy / 'skills/karma-feedback/ledger.jsonl').write_text('{}\n')
        self.assertTrue(any('undeclared non-guidance file' in x for x in validator.validate(self.copy)))

    def test_windows_ledger_claim_is_denied(self):
        import json
        path = self.copy / 'skills/karma-feedback/dependencies.json'
        manifest = json.loads(path.read_text())
        manifest['platforms'][1]['os'] = 'windows'
        path.write_text(json.dumps(manifest))
        self.assertTrue(any('Linux only' in x for x in validator.validate(self.copy)))

    def test_independent_karma_tests_use_only_synthetic_state(self):
        target = Path(self.tmp.name) / 'standalone-karma'
        shutil.copytree(ROOT / 'skills/karma-feedback', target)
        untouched = Path(self.tmp.name) / 'must-not-touch' / 'ledger.jsonl'
        result = subprocess.run(
            [sys.executable, '-I', '-B', '-m', 'unittest', 'discover',
             '-s', str(target / 'scripts'), '-p', 'test_*.py', '-q'],
            cwd=self.tmp.name,
            env={'PATH': os.defpath, 'HOME': self.tmp.name, 'TWP_KARMA_LEDGER': str(untouched)},
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertFalse(untouched.exists())

    def test_standalone_karma_cli_round_trip(self):
        target = Path(self.tmp.name) / 'standalone-cli'
        shutil.copytree(ROOT / 'skills/karma-feedback', target)
        ledger = Path(self.tmp.name) / 'synthetic-state' / 'ledger.jsonl'
        env = {'PATH': os.defpath, 'HOME': self.tmp.name, 'TWP_KARMA_LEDGER': str(ledger)}

        def run(*args):
            result = subprocess.run(
                [sys.executable, '-I', '-B', str(target / 'scripts/karma.py'), *args],
                env=env, cwd=self.tmp.name, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            return result.stdout

        self.assertIn('Recorded K+', run('add', 'positive', '--reason', 'synthetic clarity'))
        self.assertIn('Recorded K-', run('add', 'negative', '--reason', 'synthetic friction'))
        self.assertIn('K+ 1 | K- 1 (kept separate)', run('status'))
        review = run('review')
        self.assertIn('no net score', review)
        self.assertIn('synthetic clarity', review)
        self.assertIn('synthetic friction', review)
        self.assertEqual(0o600, ledger.stat().st_mode & 0o777)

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
