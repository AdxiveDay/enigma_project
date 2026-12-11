"""My own Phase 1 tests."""
import unittest

from enigma_starter_simplified import Plugboard, make_machine


class TestEnigmaStudent(unittest.TestCase):
    def test_overlapping_plugboard_pair_is_rejected(self):
        with self.assertRaises(ValueError):
            Plugboard(("AB", "BC"))

    def test_more_than_ten_pairs_is_rejected(self):
        pairs = ("AB", "CD", "EF", "GH", "IJ", "KL", "MN", "OP", "QR", "ST", "UV")
        with self.assertRaises(ValueError):
            Plugboard(pairs)

    def test_bad_positions_do_not_partially_update(self):
        machine = make_machine("ADU")
        with self.assertRaises(ValueError):
            machine.set_positions("B?B")
        self.assertEqual(machine.positions, "ADU")

    def test_nonletters_are_dropped_and_do_not_step(self):
        machine = make_machine()
        self.assertEqual(machine.process_text(" 123 !?"), "")
        self.assertEqual(machine.positions, "AAA")

    def test_round_trip_with_fresh_machines(self):
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        ciphertext = make_machine(**settings).process_text("ATTACK")
        self.assertEqual(make_machine(**settings).process_text(ciphertext), "ATTACK")

    def test_no_letter_encrypts_to_itself(self):
        plaintext = "A" * 200
        self.assertNotIn("A", make_machine().process_text(plaintext))

    def test_reference_vector(self):
        self.assertEqual(make_machine().process_text("HELLO WORLD"), "ILBDAAMTAZ")


if __name__ == "__main__":
    unittest.main()
