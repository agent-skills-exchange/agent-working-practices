"""Guard the agreed CI guidance; these checks do not prove build performance."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CiGuidance(unittest.TestCase):
    def test_owner_requires_measured_image_choice_and_costs(self):
        text = (ROOT / 'skills/anticipate-delivery/SKILL.md').read_text()
        for requirement in (
            '## P0: CI build efficiency',
            'queue, setup, download, extraction,',
            'When repeated toolchain setup dominates',
            'verified immutable digest',
            'intentional toolchain changes, not each application commit',
            'persistent local Docker layers',
            'caches separate, verified and job-private',
            'image build, pull and unpack, cache capture and restore, cleanup',
            'retained storage',
            'one-time image production separately',
            'Images do not fix queue contention',
            'do not inherently save time',
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

    def test_image_choice_preserves_trust_privacy_and_gates(self):
        text = (ROOT / 'skills/anticipate-delivery/SKILL.md').read_text()
        for requirement in (
            'reviewed, accepted source',
            'least-privilege permissions',
            'minimal allowlisted context',
            'exclude application source, private assets/dependencies, credentials',
            'version/checksum checks',
            'known-source cold recovery path',
            'Preserve required tests, review, genuine current-source CI',
            'security controls',
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

    def test_working_patterns_keeps_short_optional_reference(self):
        text = (ROOT / 'skills/working-patterns/SKILL.md').read_text()
        section = text.split('CI build efficiency is P0.', 1)[1].split('\n1.', 1)[0]
        self.assertIn('optional anticipate-delivery skill owns the full procedure', section)
        self.assertIn('digest-pinned prebuilt images', section)
        self.assertIn('Include image/cache overhead', section)
        self.assertIn('every required gate', section)

    def test_public_toolchain_choice_is_explicit_and_never_a_silent_fallback(self):
        text = (ROOT / 'skills/anticipate-delivery/SKILL.md').read_text()
        for requirement in (
            "account's repository limits and available credential scopes",
            'when the user explicitly selects that visibility',
            'Public pulls may need no credential',
            'complete allowlisted context, image history and installed inventory',
            'absent from every\nlayer, not just deleted in a later layer',
            'Keep project caches separate and\nprivate',
            'exact resulting scope before acting',
            'does not authorise a public fallback, billing change or broader token',
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)


if __name__ == '__main__':
    unittest.main()
