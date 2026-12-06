"""Unit tests for the alert parser in scripts/gmail_intake.py (no network, no Gmail)."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'scripts'))
import gmail_intake  # noqa: E402

SEP = '\n' + '-' * 20 + '\n'
ALERT = SEP.join([
    'Your job alert for automation\n3 new jobs match your preferences.',
    'AI Automation Builder\nTailwind Traders\nSpringfield (Hybrid)\nActively recruiting\n'
    'View job: https://www.linkedin.com/comm/jobs/view/7001/?trackingId=x&refId=ssid_42',
    'Business Systems Engineer\nAdventure Works\nSpringfield\n2 connections\n'
    'View job: https://www.linkedin.com/jobs/view/7002/?refId=ssid_99',
    'Promoted\nSee all jobs\nhttps://www.linkedin.com/jobs/search',
])


class ParseCards(unittest.TestCase):
    def test_splits_cards_and_maps_searches(self):
        cards = gmail_intake.parse_cards(ALERT, {'42': 'A'})
        self.assertEqual([c['job_id'] for c in cards], ['7001', '7002'])
        first, second = cards
        self.assertEqual((first['title'], first['company'], first['location']),
                         ('AI Automation Builder', 'Tailwind Traders', 'Springfield (Hybrid)'))
        self.assertEqual(first['search'], 'A')
        self.assertTrue(first['actively_hiring'])
        self.assertEqual(second['search'], 'other')
        self.assertEqual(second['connections'], 2)

    def test_search_id_spec(self):
        self.assertEqual(gmail_intake.parse_search_ids('11=A, 22=B,bad,=C'), {'11': 'A', '22': 'B'})
        self.assertEqual(gmail_intake.parse_search_ids(''), {})


if __name__ == '__main__':
    unittest.main()
