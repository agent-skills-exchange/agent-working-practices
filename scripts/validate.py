"""Offline package checks; no host configuration, network or skill execution."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

NAMES = frozenset({
    'shoshin-known-unknowns', 'muda-jidoka', 'poka-yoke',
    'anticipate-delivery', 'action-risk-colour',
})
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
        errors.append('dependency declaration must cover exactly the five skills')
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
            if manifest.get('schema_version') != 1 or manifest.get('features') != ['guidance']:
                errors.append(f'{name}: invalid dependency profile version/features')
            for field in ('hosts', 'software', 'skills', 'network', 'credentials', 'lockfiles'):
                if manifest.get(field) != []:
                    errors.append(f'{name}: dependency change requires reviewed immutable pins: {field}')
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
