import tempfile
import unittest
import zipfile
from pathlib import Path

from infrastructure_model.bridges.nbi_archive import (
    NbiArchiveError,
    read_nbi_archive,
)


class TestNbiArchiveReader(unittest.TestCase):
    def make_zip(self, root, rows, filename="2025del.zip"):
        path = Path(root) / filename
        with zipfile.ZipFile(path, "w") as archive:
            text = (
                "STATE_CODE_001,STRUCTURE_NUMBER_008,RECORD_TYPE_005A,VALUE\n"
                + "\n".join(rows)
                + "\n"
            )
            archive.writestr("CO25.txt", text)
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
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr(
                    "CO25.txt",
                    ("STATE_CODE_001,STRUCTURE_NUMBER_008,RECORD_TYPE_005A,VALUE\\n"
                     "CO,'0001',1,caf\\xe9\\n").encode("latin-1"),
                )
            _, members, rows = read_nbi_archive(path, states=("CO",))
            self.assertEqual(members[0].row_count, 1)
            self.assertEqual(rows[0]["source_text_encoding"], "latin-1")
            self.assertEqual(rows[0]["fields"]["VALUE"], "caf\u00e9")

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
