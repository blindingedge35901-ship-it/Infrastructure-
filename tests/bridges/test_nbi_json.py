import hashlib, json, tempfile, unittest
from pathlib import Path
from infrastructure_model.bridges.nbi_json import NbiJsonError, read_nbi_json

class TestLosslessNbiJson(unittest.TestCase):
    def write(self, d, value, bom=False):
        p=Path(d)/"sample.json"; s=json.dumps(value)
        p.write_text((chr(0xfeff) if bom else "")+s, encoding="utf-8"); return p

    def test_preserves_feature_routes_and_raw_values(self):
        pld=[{"BID01":"0007","Features":[{"BF01":"H01","Routes":[{"BRT01":"R01"}]}],"Elements":[]}]
        with tempfile.TemporaryDirectory() as d:
            m,b,c=read_nbi_json(self.write(d,pld))
            self.assertEqual(b[0]["BID01"],"0007")
            self.assertEqual(c["Features"][0]["raw_data"],pld[0]["Features"][0])
            self.assertEqual(c["Routes"][0]["raw_data"]["BRT01"],"R01")
            self.assertEqual(m.collection_presence["Elements"]["empty"],1)
            self.assertEqual(m.route_presence["populated"],1)

    def test_routes_missing_null_empty_populated(self):
        pld=[{"BID01":"1","Features":[{"x":1},{"Routes":None},{"Routes":[]},{"Routes":[{"r":1}]}]}]
        with tempfile.TemporaryDirectory() as d:
            m,_,c=read_nbi_json(self.write(d,pld))
            self.assertEqual(m.route_presence,{"missing":1,"null":1,"empty":1,"populated":1})
            self.assertNotIn("Routes",c["Features"][0]["raw_data"])
            self.assertIsNone(c["Features"][1]["raw_data"]["Routes"])
            self.assertEqual(c["Features"][2]["raw_data"]["Routes"],[])
            self.assertEqual(len(c["Routes"]),1)

    def test_hash_is_of_exact_parsed_bytes_and_bom_works(self):
        with tempfile.TemporaryDirectory() as d:
            p=self.write(d,[{"BID01":"0001"}]); raw=p.read_bytes()
            m,b,_=read_nbi_json(p)
            self.assertEqual(m.sha256,hashlib.sha256(raw).hexdigest())
            self.assertEqual(m.byte_count,len(raw)); self.assertEqual(b[0]["BID01"],"0001")

    def test_duplicate_ids_are_flagged_not_dropped(self):
        with tempfile.TemporaryDirectory() as d:
            m,b,_=read_nbi_json(self.write(d,[{"BID01":"1"},{"BID01":"1"}]))
            self.assertEqual(len(b),2); self.assertEqual(m.duplicate_bridge_ids,{"1":2})

    def test_invalid_outer_shape_and_children_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(NbiJsonError): read_nbi_json(self.write(d,{"BID01":"1"}))
            with self.assertRaises(NbiJsonError): read_nbi_json(self.write(d,[{"Elements":{"x":1}}]))
            with self.assertRaisesRegex(NbiJsonError,"Routes is not an array"):
                read_nbi_json(self.write(d,[{"Features":[{"Routes":{"x":1}}]}]))

if __name__=="__main__": unittest.main()
