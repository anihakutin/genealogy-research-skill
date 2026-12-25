import copy
import importlib.util
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("validator", ROOT / "genealogy-research/scripts/validate_bundle.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.bundle = json.loads((ROOT / "tests/fictional_bundle.json").read_text())

    def test_valid_synthetic_bundle(self):
        self.assertEqual(module.validate(self.bundle), [])

    def test_duplicate_hash_not_duplicate_person(self):
        a = copy.deepcopy(self.bundle["artifacts"][0]); a["id"] = "a2"
        self.bundle["artifacts"].append(a)
        self.assertTrue(any("duplicate artifact hash" in e for e in module.validate(self.bundle)))

    def test_dangling_reference(self):
        self.bundle["assertions"][0]["subject_id"] = "missing"
        self.assertTrue(any("missing people reference" in e for e in module.validate(self.bundle)))

    def test_documented_claim_requires_source(self):
        self.bundle["assertions"][0]["evidence"] = []
        self.assertTrue(any("requires supporting source" in e for e in module.validate(self.bundle)))

    def test_established_parent_cycle(self):
        r = copy.deepcopy(self.bundle["relationships"][0])
        r.update(id="r2", from_id="p2", to_id="p1")
        self.bundle["relationships"].append(r)
        self.assertTrue(any("cycle" in e for e in module.validate(self.bundle)))

    def test_conflicting_transitive_identity(self):
        for i, a, b in [(2,"p1","p2"),(3,"p1","p3")]:
            m=copy.deepcopy(self.bundle["matches"][0]);m.update(id=f"m{i}",left_id=a,right_id=b,decision="same_person")
            self.bundle["matches"].append(m)
        self.assertTrue(any("conflicting approved identity" in e for e in module.validate(self.bundle)))

    def test_private_restricted_artifact(self):
        self.bundle["artifacts"][0]["visibility"] = "public"
        self.assertTrue(any("reproduction rights" in e for e in module.validate(self.bundle)))

    def test_public_living_person(self):
        self.bundle["people"][0].update(visibility="public",living_status="living")
        self.assertTrue(any("consent policy" in e for e in module.validate(self.bundle)))

    def test_pending_public_claim(self):
        self.bundle["assertions"][0].update(visibility="public",review="pending")
        self.assertTrue(any("unreviewed public" in e for e in module.validate(self.bundle)))

    def test_reversed_date(self):
        self.bundle["events"][0]["date"]["end"] = "1940-02-01"
        self.assertTrue(any("reversed date interval" in e for e in module.validate(self.bundle)))

    def test_source_cycle(self):
        self.bundle["sources"][0]["underlying_source_id"] = "s2"
        self.assertTrue(any("sources: cycle" in e for e in module.validate(self.bundle)))

    def test_unknown_fate_without_evidence(self):
        self.assertEqual(module.validate(self.bundle), [])

if __name__ == "__main__":
    unittest.main()
