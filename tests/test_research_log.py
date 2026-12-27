import importlib.util
import pathlib
import tempfile
import unittest
import json

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("research_log", ROOT / "genealogy-research/scripts/research_log.py")
log = importlib.util.module_from_spec(spec)
spec.loader.exec_module(log)

class ResearchLogTests(unittest.TestCase):
    def setUp(self):
        self.search={"kind":"search","id":"s1","researcher":"reader","repository":"fictional archive","collection":"births",
                     "locator":"book 123","target":"A. Example","query":"A. Example","filters":"1880–1885",
                     "coverage":"yearly index, 1880–1885","observation_type":"index","status":"no_match"}
    def test_negative_without_control_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path=pathlib.Path(directory)/"private.jsonl"
            with self.assertRaises(ValueError):
                log.append(path,self.search)
            self.assertFalse(path.exists())
    def test_controlled_negative_logged(self):
        self.search.update(control_retrieved=True,control_query="B. Sample",control_result="found act 18",
                           control_locator="book 123 act 18",control_scope="same index and date filters")
        with tempfile.TemporaryDirectory() as directory:
            path=pathlib.Path(directory)/"private.jsonl"
            log.append(path,self.search)
            self.assertEqual(json.loads(path.read_text())["status"],"no_match")
    def test_blocked_requires_reason_and_next_step(self):
        self.search["status"]="blocked"
        self.assertTrue(log.validate(self.search))
        self.search.update(limitation="sign-in required",next_step="user opens authorized viewer")
        self.assertEqual(log.validate(self.search),[])
    def test_read_requires_actual_page_description(self):
        row={"kind":"page","id":"p1","researcher":"reader","repository":"fictional archive","collection":"births",
             "locator":"book 123","page":"34","observed_content":"","legibility":"clear"}
        self.assertTrue(log.validate(row))
        row["observed_content"]="acts 17–19, target name not seen"
        self.assertEqual(log.validate(row),[])

if __name__=="__main__":
    unittest.main()
