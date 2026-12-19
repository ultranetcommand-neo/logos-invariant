"""Invented tokens and deterministic arithmetic only. No repository or corpus reads."""
from fractions import Fraction as F
from unittest import TestCase
from unittest.mock import patch
import unittest
import xml.etree.ElementTree as ET

import engine as e


def xml(words, ref='Test.1.1'):
    return f'<book xmlns="urn:test"><verse osisID="{ref}">{words}</verse></book>'.encode()


class WordTests(TestCase):
    def test_shape(self):
        self.assertFalse(e.measure('ו')['hit'])       # T3, too small
        self.assertTrue(e.measure('יה')['hit'])       # T5
        self.assertFalse(e.measure('כא')['hit'])      # T6, even
        self.assertIsNone(e.measure('ב')['triangular_index'])
        self.assertTrue(e.measure('כח')['hit'])       # T7

    def test_normalization(self):
        self.assertEqual(e.normalize('ּ/ךםןףץ.־!'), 'כמנפצ')
        self.assertEqual(e.normalize('יֶ/הּ'), 'יה')

    def test_tags(self):
        def tag(lemma, morph):
            return e.noun(ET.Element('w', lemma=lemma, morph=morph))
        self.assertEqual(tag('b/0008 a', 'HR/Ncmsa'), (8, True))
        self.assertEqual(tag('8', 'HNcmsc/Sp3ms'), (8, True))
        self.assertEqual(tag('8', 'HNcmsa'), (8, False))
        for bad in ['ANcmsa', 'HNp', 'HVqp3ms', '', 'HC/Ncmsa/Ncmsa', 'HNcmsa/']:
            self.assertIsNone(tag('8', bad))
        self.assertIsNone(tag('8/7', 'HNcmsa'))
        self.assertIsNone(tag('', 'HNcmsa'))

    def test_first_occurrence(self):
        raw = xml('<w lemma="8" morph="HV">ג</w><w lemma="8" morph="HNcmsa">י/ה</w>'
                  '<w lemma="8" morph="HNcmsa">ו</w>', e.ANCHOR)
        a = e.find_anchor(raw, 8, 'יה')
        self.assertEqual(a['position'], 2)
        self.assertTrue(a['hit'])
        with self.assertRaises(ValueError):
            e.find_anchor(raw, 8, 'ו')

    def test_one_vote_and_no_neighbor_credit(self):
        raw = xml('<w lemma="b/216" morph="HR/Ncmsa">ב/ג</w>'
                  '<w lemma="b/216" morph="HR/Ncmsa">בּ/ג</w>'
                  '<w lemma="k/8" morph="HR/Ncmsa">י/ה</w>'
                  '<w lemma="k/215" morph="HR/V">י/ה</w>'
                  '<w lemma="k/1216" morph="HR/Ncmsa">ח/ז</w>'
                  '<note><w lemma="8" morph="HNcmsa/Sp">ב/ב</w></note>'
                  '<w lemma="216" morph="HNcmsa">יה</w>'
                  '<w lemma="b/216" morph="HR/Ncmsa">ח/ח</w>')
        bags, refs, n, _ = e.collect([('Test', raw)], excluded='חח')
        self.assertEqual((n, bags[216], bags[8]), (1, {'בג': 2}, {'יה': 1}))
        self.assertEqual(refs['בג'], [['Test.1.1', 1], ['Test.1.1', 2]])
        result = e.compare(bags, refs)
        self.assertEqual((result['hits'], result['size'], result['controls']), (0, 1, 2))
        self.assertEqual(result['status'], 'insufficient_controls')

    def test_matching(self):
        self.assertEqual(e.stratum(['א', 'בב', 'גגג', 'דדדד']), (2, 2))
        self.assertEqual(e.stratum(['א', 'בב', 'גגג']), (2, 1))
        self.assertEqual(e.compare({}, {})['status'], 'target_absent')

    def test_thresholds(self):
        peers = [F(1, 4)] * 19
        yes = e.decision(2, 4, peers)
        self.assertEqual((yes['rank_tail'], yes['status']), ('1/20', 'pass'))
        tied = e.decision(2, 4, [F(1, 2)] + [F(0)] * 18)
        self.assertEqual((tied['rank_tail'], tied['ties'], tied['status']), ('1/10', 1, 'fail'))
        self.assertEqual(e.decision(1, 2, peers)['status'], 'fail')
        self.assertEqual(e.decision(2, 4, [F(1, 3)] * 19)['status'], 'fail')
        self.assertEqual(e.decision(2, 4, [F(0)] * 19)['status'], 'pass')
        self.assertEqual(e.decision(2, 4, peers[:-1])['status'], 'insufficient_controls')
        self.assertEqual(e.decision(2, 4, [])['status'], 'insufficient_controls')

    def test_both_decisions_with_invented_inputs(self):
        # Keep a failed exact word visible even when a different family test passes.
        words = '<w lemma="b/216" morph="HR/Ncmsa">י/ה</w>' \
                '<w lemma="k/216" morph="HR/Ncmsa">כ/ח</w>'
        for i in range(40, 59):
            words += f'<w lemma="b/{i}" morph="HR/Ncmsa">ב/ב</w>' \
                     f'<w lemma="c/{i}" morph="HC/Ncmsa">ו/א</w>'
        bags, refs, _, _ = e.collect([('Test', xml(words))])
        with patch.object(e, 'find_anchor', return_value={'hit': False}), \
             patch.object(e, 'collect', return_value=(bags, refs, 19153, {})):
            out = e.evaluate({'Gen': b''})
        self.assertFalse(out['joint_pass'])
        self.assertEqual(out['P2']['status'], 'pass')
        self.assertEqual(out['P2']['rank_tail'], '1/20')

    def test_lock_and_source_guards(self):
        with self.assertRaises(ValueError):
            e.check_lock('0' * 64)
        data = {'revision': 'fake', 'files': {'wlc/Gen.xml': {'blob': 'fake'}}}
        data['files'].update({f'wlc/X{i}.xml': {'blob': 'fake', 'sha256': e.digest(b'x')}
                              for i in range(37)})
        with patch.object(e, 'git', side_effect=lambda _, verb, spec:
                          b'fake' if verb == 'rev-parse' else b'x'):
            books, _ = e.load_books(None, data)
            self.assertEqual(len(books), 38)
            data['files']['wlc/X1.xml']['sha256'] = 'changed'
            with self.assertRaises(ValueError):
                e.load_books(None, data)


if __name__ == '__main__':
    unittest.main()
