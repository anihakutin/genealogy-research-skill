import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("audit_gedcom", ROOT / "genealogy-research/scripts/audit_gedcom.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

class GedcomAuditTests(unittest.TestCase):
    def setUp(self):
        self.tree = audit.read_tree(ROOT / "tests/fictional_tree.ged")

    def test_same_book_different_act_is_not_shared(self):
        result = audit.audit(self.tree, "@I1@")
        self.assertEqual(result["ancestors"], 3)
        self.assertEqual(result["parent_edges"][0]["parent"], "@I3@")
        self.assertFalse(result["parent_edges"][0]["shared_page_citations"])
        exact = next(e for e in result["parent_edges"] if e["parent"]=="@I2@")
        self.assertEqual(exact["shared_page_citations"], [("@S1@", "act 19")])
        self.assertEqual(exact["review"], "inspect shared citation")

    def test_death_before_child_birth_is_flagged(self):
        issues = audit.audit(self.tree, "@I1@")["issues"]
        self.assertIn({"kind":"parent_death_before_birth_review","child":"@I2@","parent":"@I4@"},issues)

    def test_approximate_dates_are_not_exact(self):
        self.assertIsNone(audit.year(self.tree["@I3@"],"BIRT"))

    def test_cycle_terminates(self):
        self.tree["@F2@"]["children"].append({"tag":"WIFE","value":"@I1@","children":[]})
        result=audit.audit(self.tree,"@I1@")
        self.assertTrue(any(i["kind"]=="ancestor_cycle" for i in result["issues"]))

    def test_adoption_not_biological_chronology(self):
        famc=audit.children(self.tree["@I2@"],"FAMC")[0]
        famc["children"].append({"tag":"PEDI","value":"adopted","children":[]})
        result=audit.audit(self.tree,"@I1@")
        self.assertFalse(any(i["kind"]=="parent_death_before_birth_review" for i in result["issues"]))

    def test_dangling_reference(self):
        self.tree["@F2@"]["children"].append({"tag":"WIFE","value":"@UNKNOWN@","children":[]})
        self.assertTrue(any(i["kind"]=="missing_parent" for i in audit.audit(self.tree,"@I1@")["issues"]))

if __name__=="__main__":
    unittest.main()
