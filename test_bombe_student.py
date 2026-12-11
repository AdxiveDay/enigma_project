"""My own Phase 2 tests."""
import unittest

from bombe_starter_simplified import BombeSimulator, CribMenu, crib_alignments
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')


class TestBombeStudent(unittest.TestCase):
    def test_invalid_crib(self):
        # Longer than the ciphertext: no alignment at all.
        self.assertEqual(crib_alignments('ABC', 'ABCDE'), [])
        # Same letter in the same place: the menu must refuse it.
        with self.assertRaises(ValueError):
            CribMenu('ABC', 'AXY', 0)

    def test_contradiction_is_raised(self):
        plaintext = 'CRYPTOGRAPHYANDCODING'
        ciphertext = make_machine('ABC', ('AZ', 'BY', 'CM')).process_text(plaintext)
        attack = BombeSimulator(ciphertext, plaintext)
        # The true partner of C is M, so guessing A must fail.
        with self.assertRaises(ValueError):
            attack.propagate(attack.menu(0), ORDER, 'ABC', 'C', 'A')

    def test_short_crib_gives_several_candidates(self):
        ciphertext = make_machine('ABC').process_text('HI')
        attack = BombeSimulator(ciphertext, 'HI')
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=[0])
        self.assertIn((ORDER, 'ABC', 0), matches)
        self.assertGreater(len(matches), 1)


if __name__ == '__main__':
    unittest.main()
