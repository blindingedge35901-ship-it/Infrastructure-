import unittest

from infrastructure_model.bridges.coordinates import decode_nbi_dms


class TestLegacyNbiCoordinateDecoder(unittest.TestCase):
    def test_decodes_latitude_with_hundredths_of_seconds(self):
        self.assertAlmostEqual(decode_nbi_dms("35271855", degree_digits=2, sign=1), 35.4551527778)

    def test_decodes_west_longitude_with_explicit_negative_sign(self):
        self.assertAlmostEqual(decode_nbi_dms("081055065", degree_digits=3, sign=-1), -81.0974027778)

    def test_all_zero_and_blank_are_missing(self):
        self.assertIsNone(decode_nbi_dms("00000000", degree_digits=2, sign=1))
        self.assertIsNone(decode_nbi_dms("         ", degree_digits=3, sign=-1))
        self.assertIsNone(decode_nbi_dms(None, degree_digits=2, sign=1))

    def test_rejects_invalid_width_and_non_digits(self):
        for value in ("3527185", "35A71855", " 35271855 "):
            with self.subTest(value=value), self.assertRaises(ValueError):
                decode_nbi_dms(value, degree_digits=2, sign=1)

    def test_rejects_invalid_minutes_and_seconds(self):
        for value in ("38944289", "40779776"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                decode_nbi_dms(value, degree_digits=2, sign=1)

    def test_rejects_out_of_range_degrees(self):
        with self.assertRaises(ValueError):
            decode_nbi_dms("91000000", degree_digits=2, sign=1)
        with self.assertRaises(ValueError):
            decode_nbi_dms("181000000", degree_digits=3, sign=-1)

    def test_requires_explicit_sign_and_supported_width(self):
        with self.assertRaises(ValueError):
            decode_nbi_dms("081055065", degree_digits=3, sign=0)
        with self.assertRaises(ValueError):
            decode_nbi_dms("081055065", degree_digits=4, sign=-1)


if __name__ == "__main__":
    unittest.main()
