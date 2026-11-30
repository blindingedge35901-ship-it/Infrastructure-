import tempfile
import unittest
import zipfile
from pathlib import Path

from infrastructure_model.bridges.nbi_archive import (
    NbiArchiveError,
    read_nbi_archive,
)


class TestNbiArchiveReader(unittest.TestCase):
    def make_zip(self, root, rows, filename="2025del.zip", member="CO25.txt"):
        path = Path(root) / filename
        with zipfile.ZipFile(path, "w") as archive:
            text = (
                "STATE_CODE_001,STRUCTURE_NUMBER_008,RECORD_TYPE_005A,VALUE\n"
                + "\n".join(rows)
                + "\n"
            )
            archive.writestr(member, text)
        return path

    def test_preserves_rows_and_duplicates_with_provenance(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_zip(
                directory,
                ["08,'0001',1,A", "08,'0001',1,B", "08,'0002',2,C"],
            )
            manifest, members, rows = read_nbi_archive(path, states=("CO",))
            self.assertEqual(manifest.year, 2025)
            self.assertEqual(members[0].row_count, 3)
            self.assertEqual(members[0].type1_duplicate_ids, {"0001": 2})
            self.assertEqual(rows[0]["structure_number_raw"], "0001")
            self.assertEqual(rows[1]["source_row_ordinal"], 2)
            self.assertEqual(rows[0]["fields"]["VALUE"], "A")

    def test_duplicate_groups_and_excess_occurrences_are_counted_separately(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_zip(
                directory,
                [
                    "08,'A',1,first",
                    "08,'A',1,second",
                    "08,'A',1,third",
                    "08,'B',1,fourth",
                    "08,'B',1,fifth",
                    "08,'C',1,sixth",
                ],
            )
            _, members, rows = read_nbi_archive(path, states=("CO",))
            duplicates = members[0].type1_duplicate_ids
            self.assertEqual(duplicates, {"A": 3, "B": 2})
            self.assertEqual(len(duplicates), 2)
            self.assertEqual(sum(count - 1 for count in duplicates.values()), 3)
            self.assertEqual(len(rows), 6)

    def test_duplicate_key_comparison_preserves_exact_raw_whitespace(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_zip(
                directory,
                [
                    "08,'A',1,first",
                    "08,'A',1,second",
                    "08,' A',1,leading-space",
                    "08,'A ',1,trailing-space",
                ],
            )
            _, members, _ = read_nbi_archive(path, states=("CO",))
            self.assertEqual(members[0].type1_duplicate_ids, {"A": 2})

    def test_malformed_width_is_retained_not_mapped(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_zip(
                directory, ["08,'0001',1,A,EXTRA", "08,'0002',1,B"]
            )
            _, members, rows = read_nbi_archive(path, states=("CO",))
            self.assertEqual(members[0].long_rows, 1)
            self.assertIsNone(rows[0]["fields"])
            self.assertEqual(rows[0]["raw_values"][-1], "EXTRA")
            self.assertEqual(rows[1]["fields"]["VALUE"], "B")

    def test_falls_back_to_latin1_for_legacy_member_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "2025del.zip"
            payload = (
                b"STATE_CODE_001,STRUCTURE_NUMBER_008,RECORD_TYPE_005A,VALUE\n"
                + b"CO,'0001',1,caf"
                + bytes([0xE9])
                + b"\n"
            )
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("CO25.txt", payload)
            _, members, rows = read_nbi_archive(path, states=("CO",))
            self.assertEqual(members[0].row_count, 1)
            self.assertEqual(rows[0]["source_text_encoding"], "latin-1")
            self.assertEqual(rows[0]["fields"]["VALUE"], "café")

    def test_accepts_2012_four_digit_member_suffix(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_zip(
                directory,
                ["08,'0001',1,A"],
                filename="2012del.zip",
                member="CO2012.txt",
            )
            manifest, members, rows = read_nbi_archive(path, states=("CO",))
            self.assertEqual(manifest.year, 2012)
            self.assertEqual(len(members), 1)
            self.assertEqual(members[0].member_name, "CO2012.txt")
            self.assertEqual(rows[0]["source_year"], 2012)

    def test_accepts_unsuffixed_state_member_with_explicit_year(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_zip(
                directory,
                ["54,'0001',1,A"],
                filename="2017del.zip",
                member="WV.txt",
            )
            manifest, members, rows = read_nbi_archive(
                path, year=2017, states=("WV",)
            )
            self.assertEqual(manifest.year, 2017)
            self.assertEqual(len(members), 1)
            self.assertEqual(members[0].member_name, "WV.txt")
            self.assertEqual(members[0].state_code, "WV")
            self.assertEqual(members[0].record_type_counts, {"1": 1})
            self.assertEqual(rows[0]["source_member"], "WV.txt")

    def test_single_quote_doubling_does_not_swallow_following_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "2025del.zip"
            payload = (
                "STATE_CODE_001,STRUCTURE_NUMBER_008,RECORD_TYPE_005A,TEXT,NEXT\\n"
                "CO,'0001',1,'OP'',99.99\\n"
            )
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("CO25.txt", payload)
            _, members, rows = read_nbi_archive(path, states=("CO",))
            self.assertEqual(members[0].row_count, 1)
            self.assertEqual(members[0].valid_width_rows, 1)
            self.assertEqual(members[0].short_rows + members[0].long_rows, 0)
            self.assertEqual(rows[0]["fields"]["TEXT"], "OP'")
            self.assertEqual(rows[0]["fields"]["NEXT"], "99.99")

    def test_rejects_duplicate_headers_and_bad_zip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "2025del.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("CO25.txt", "A,A\n1,2\n")
            with self.assertRaises(NbiArchiveError):
                read_nbi_archive(path)
            bad = Path(directory) / "2024del.zip"
            bad.write_text("not a zip")
            with self.assertRaises(NbiArchiveError):
                read_nbi_archive(bad)


if __name__ == "__main__":
    unittest.main()
