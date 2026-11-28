import json
import tempfile
import unittest
from pathlib import Path

from infrastructure_model.bridges.nbi_json import NbiJsonError, read_nbi_json


class TestLosslessNbiJsonIngestion(unittest.TestCase):
    def write_json(self, directory, payload):
        path = Path(directory) / "sample.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def test_preserves_raw_values_and_separates_nested_collections(self):
        payload = [{
            "BID01": "0007", "BL01": 8, "BC01": "7",
            "Features": [{"BF01": "H01", "Routes": [{"BRT01": "R01"}]}],
            "Inspections": [{"BIE02": "20260101"}],
            "Elements": [],
        }]
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_json(directory, payload)
            manifest, bridges, children = read_nbi_json(path)
            self.assertEqual(manifest.bridge_count, 1)
            self.assertEqual(bridges[0]["BID01"], "0007")
            self.assertEqual(bridges[0]["BC01"], "7")
            self.assertEqual(children["Features"][0]["raw_data"], {"BF01": "H01"})
            self.assertEqual(children["Routes"][0]["feature_source_ordinal"], 0)
            self.assertEqual(children["Routes"][0]["raw_data"]["BRT01"], "R01")
            self.assertEqual(manifest.collection_presence["Elements"]["empty"], 1)
            self.assertEqual(manifest.collection_presence["Works"]["missing"], 1)

    def test_flags_duplicate_bridge_ids_without_dropping_records(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_json(directory, [{"BID01": "0001"}, {"BID01": "0001"}])
            manifest, bridges, _ = read_nbi_json(path)
            self.assertEqual(len(bridges), 2)
            self.assertEqual(manifest.duplicate_bridge_ids, {"0001": 2})

    def test_rejects_wrong_outer_shape_and_non_object_records(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_json(directory, {"BID01": "0001"})
            with self.assertRaises(NbiJsonError):
                read_nbi_json(path)
            path = self.write_json(directory, [{"BID01": "0001"}, "bad-record"])
            with self.assertRaises(NbiJsonError):
                read_nbi_json(path)

    def test_rejects_non_array_child_collection(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_json(directory, [{"BID01": "0001", "Elements": {"BE01": "12"}}])
            with self.assertRaisesRegex(NbiJsonError, "not an array"):
                read_nbi_json(path)


if __name__ == "__main__":
    unittest.main()
