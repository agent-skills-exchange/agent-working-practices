"""Offline package checks; no host configuration, network or skill execution."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

NAMES = frozenset({
    'shoshin-known-unknowns', 'muda-jidoka', 'poka-yoke',
    'anticipate-delivery', 'action-risk-colour',
    'toyota-way-practices', 'working-patterns', 'respect-for-people',
    'kyosei', 'karma-feedback',
    'project-management', 'ask-multiple-choice',
    'agent-collaboration', 'parallel-agent-lanes',
    'skill-authoring',
    'experience-aware-collaboration',
    'github-pr-submission', 'review', 'preloop',
    'saved-workflows', 'guarded-tool-workflows',
})
KARMA_SCRIPTS = frozenset({'scripts/karma.py', 'scripts/test_karma.py'})
GUARDED_SCRIPTS = frozenset({'scripts/guarded_file_pair.py',
                             'scripts/test_guarded_tool_workflows.py'})
PLANNING_TEMPLATE = 'templates/delivery-ledger.csv'
LINK = re.compile(r'\[[^\]]*\]\(([^\s)]+)\)')
PRIVATE = re.compile(r'/(?:home|Users)/[^/\s]+/|/data_drive/|BWS_ACCESS_TOKEN|TELEGRAM_BOT_TOKEN')


def validate(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    for required in ('README.md', 'LICENSE', 'CONTRIBUTING.md', 'dependencies.json',
                     'scripts/validate.py', 'tests/test_packages.py'):
        if not (root / required).is_file():
            errors.append(f'missing repository file: {required}')
    try:
        deps = json.loads((root / 'dependencies.json').read_text())
    except (OSError, ValueError):
        return errors + ['missing or invalid dependencies.json']
    if set(deps.get('skills', {})) != NAMES:
        errors.append('dependency declaration must cover exactly the named skills')
    skills = root / 'skills'
    if not skills.is_dir():
        return errors + ['missing skills directory']
    if {p.name for p in skills.iterdir()} != NAMES:
        errors.append('unexpected or missing skill directory')
    for name in sorted(NAMES):
        package = skills / name
        entry = package / 'SKILL.md'
        if not entry.is_file():
            errors.append(f'{name}: missing SKILL.md')
            continue
        content = entry.read_text()
        if not content.startswith(f'---\nname: {name}\ndescription: '):
            errors.append(f'{name}: missing or mismatched standard frontmatter')
        if content.count('\n---\n') != 1:
            errors.append(f'{name}: invalid frontmatter boundary')
        item = deps.get('skills', {}).get(name, {})
        if item != {'manifest': f'skills/{name}/dependencies.json'}:
            errors.append(f'{name}: missing collection manifest identity')
        if '  agent-skills-exchange-dependencies: dependencies.json\n' not in content:
            errors.append(f'{name}: missing dependency metadata')
        try:
            manifest = json.loads((package / 'dependencies.json').read_text())
            expected_features = {
                'karma-feedback': ['guidance', 'ledger'],
                'guarded-tool-workflows': ['guidance', 'file-comparison'],
            }.get(name, ['guidance'])
            if manifest.get('schema_version') != 1 or manifest.get('features') != expected_features:
                errors.append(f'{name}: invalid dependency profile version/features')
            for field in ('hosts', 'skills', 'network', 'credentials', 'lockfiles'):
                if manifest.get(field) != []:
                    errors.append(f'{name}: dependency change requires reviewed immutable pins: {field}')
            if name == 'karma-feedback':
                expected_software = [{
                    'id': 'python3', 'kind': 'runtime',
                    'version': {'scheme': 'pep440', 'constraint': '>=3.11'},
                    'required': True, 'applies_to': ['ledger'], 'platforms': ['linux-ledger'],
                    'installation': {'method': 'preinstalled', 'package': 'python3',
                                     'source': 'https://www.python.org/', 'instructions': 'setup.md'},
                }]
                if manifest.get('software') != expected_software:
                    errors.append(f'{name}: ledger runtime needs reviewed Linux/Python declaration')
                ledger_platforms = [x for x in manifest.get('platforms', []) if x.get('id') == 'linux-ledger']
                if len(ledger_platforms) != 1 or ledger_platforms[0].get('os') != 'linux' or ledger_platforms[0].get('applies_to') != ['ledger']:
                    errors.append(f'{name}: ledger platform must be Linux only')
                for script in KARMA_SCRIPTS:
                    if not (package / script).is_file() or (package / script).is_symlink():
                        errors.append(f'{name}: missing required first-party file: {script}')
                if not (package / 'setup.md').is_file():
                    errors.append(f'{name}: missing private-recovery/setup instructions')
            elif name == 'guarded-tool-workflows':
                expected_software = [{
                    'id': 'python3', 'kind': 'runtime',
                    'version': {'scheme': 'pep440', 'constraint': '>=3.11'},
                    'required': True, 'applies_to': ['file-comparison'],
                    'platforms': ['linux-comparison'],
                    'installation': {'method': 'preinstalled', 'package': 'python3',
                                     'source': 'https://www.python.org/', 'instructions': 'setup.md'},
                }, {
                    'id': 'linux-procfs', 'kind': 'runtime',
                    'version': {'scheme': 'none', 'constraint': ''},
                    'required': True, 'applies_to': ['file-comparison'],
                    'platforms': ['linux-comparison'],
                    'installation': {'method': 'preinstalled', 'package': 'linux-procfs',
                                     'source': 'https://docs.kernel.org/filesystems/proc.html',
                                     'instructions': 'setup.md'},
                }]
                if manifest.get('software') != expected_software:
                    errors.append(f'{name}: comparison needs declared Linux/Python runtime and procfs')
                platforms = [x for x in manifest.get('platforms', [])
                             if x.get('id') == 'linux-comparison']
                if (len(platforms) != 1 or platforms[0].get('os') != 'linux'
                        or platforms[0].get('applies_to') != ['file-comparison']):
                    errors.append(f'{name}: comparison platform must be Linux only')
            elif manifest.get('software') != []:
                errors.append(f'{name}: dependency change requires reviewed immutable pins: software')
            if name in {'project-management', 'ask-multiple-choice', 'agent-collaboration',
                        'parallel-agent-lanes', 'skill-authoring', 'experience-aware-collaboration',
                        'github-pr-submission', 'review', 'preloop',
                        'saved-workflows', 'guarded-tool-workflows'}:
                required = set() if name == 'saved-workflows' else {'setup.md'}
                required |= {
                    'project-management': {'references/requirements-and-scope.md', 'references/estimation-and-resourcing.md',
                                           'templates/issue.md', PLANNING_TEMPLATE, 'status.md'},
                    'ask-multiple-choice': {'reference.md'},
                    'agent-collaboration': {'discovery.md', 'recovery.md', 'handoff.md', 'retirement.md',
                                            'lane-check.md', 'integration-review.md'},
                    'parallel-agent-lanes': {'reference.md', 'templates.md'},
                    'skill-authoring': {'reference.md', 'templates/skill.md'},
                    'experience-aware-collaboration': {'reference.md', 'templates/brief.md'},
                    'github-pr-submission': {'reference.md'},
                    'review': {'reference.md'},
                    'preloop': {'native.md', 'recovery.md'},
                    'saved-workflows': {'references/source-notes.md'},
                    'guarded-tool-workflows': {'references/source-notes.md', *GUARDED_SCRIPTS},
                }[name]
                for relative in required:
                    if not (package / relative).is_file() or (package / relative).is_symlink():
                        errors.append(f'{name}: missing required first-party file: {relative}')
                if 'disable-model-invocation: true\n' not in content:
                    errors.append(f'{name}: missing optional activation control')
            if not manifest.get('platforms'):
                errors.append(f'{name}: missing declared platforms')
        except (OSError, ValueError):
            errors.append(f'{name}: missing or invalid dependency manifest')
        for path in package.rglob('*'):
            if path.is_symlink():
                errors.append(f'{name}: symlink is not a self-contained package: {path.name}')
                continue
            if not path.is_file():
                continue
            if path.name == 'dependencies.json':
                continue
            if name == 'karma-feedback' and path.relative_to(package).as_posix() in KARMA_SCRIPTS:
                continue
            if name == 'guarded-tool-workflows' and path.relative_to(package).as_posix() in GUARDED_SCRIPTS:
                continue
            if name == 'project-management' and path.relative_to(package).as_posix() == PLANNING_TEMPLATE:
                if path.read_text().count('\n') != 1 or not path.read_text().startswith('issue_url,requirement_source,'):
                    errors.append(f'{name}: planning template must contain only the declared synthetic header')
                continue
            if path.suffix != '.md':
                errors.append(f'{name}: undeclared non-guidance file: {path.name}')
                continue
            text = path.read_text()
            if PRIVATE.search(text):
                errors.append(f'{name}: private-source marker: {path.name}')
            for target in LINK.findall(text):
                if target.startswith(('https://', 'http://', '#')):
                    continue
                destination = (path.parent / target.split('#', 1)[0]).resolve()
                if not destination.is_relative_to(package.resolve()):
                    errors.append(f'{name}: required link escapes package: {target}')
                elif not destination.is_file():
                    errors.append(f'{name}: missing linked file: {target}')
    return errors


if __name__ == '__main__':
    problems = validate(Path(__file__).resolve().parents[1])
    for problem in problems:
        print(problem, file=sys.stderr)
    print(json.dumps({'valid': not problems, 'skills': len(NAMES), 'errors': len(problems)}))
    raise SystemExit(bool(problems))
