"""Regression for upstream adding a proofing language beside the Hebrew overlay."""
import unittest

from apply_code_overlay import proofing_language_count


class ProofingLanguageCountTests(unittest.TestCase):
    def test_upstream_growth_and_idempotency(self):
        for count in (17, 18, 19):
            rows = ''.join(f'    ("lang-{n}", "Language {n}"),\n' for n in range(count))
            source = 'pub(crate) const PROOFING_LANGUAGES: [(&str, &str); 17] = [\n' + rows + '];\n'
            fixed = proofing_language_count(source)
            self.assertIn(f'; {count}] = [', fixed)
            self.assertEqual(proofing_language_count(fixed), fixed)


if __name__ == '__main__':
    unittest.main()
