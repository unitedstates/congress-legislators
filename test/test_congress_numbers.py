#!/usr/bin/env python
"""
Unit tests for the Congress number helpers in utils.py.
Run from root `congress-legislators` dir:
`python test/test_congress_numbers.py`
"""
import sys
import unittest
from datetime import date

sys.path.insert(0, "scripts")
from utils import congress_from_legislative_year, legislative_year


class TestCongressFromLegislativeYear(unittest.TestCase):
    def test_both_years_of_a_congress(self):
        self.assertEqual(congress_from_legislative_year(2025), 119)
        self.assertEqual(congress_from_legislative_year(2026), 119)
        self.assertEqual(congress_from_legislative_year(2027), 120)

    def test_term_that_starts_in_an_even_year(self):
        # Rep. Tedford was sworn in on 2026-11-30, in the 119th Congress.
        year = legislative_year(date(2026, 11, 30))
        self.assertEqual(congress_from_legislative_year(year), 119)


if __name__ == "__main__":
    unittest.main()
