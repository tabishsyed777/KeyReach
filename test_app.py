import unittest,itertools
from app import solve, cost

class ModelTests(unittest.TestCase):
    def test_known_cost(self):
        self.assertEqual(cost("abc","acca"),4)
    def test_optimal(self):
        sample="acacacbc"
        out=solve({"keys":"abc","sample":sample})
        self.assertEqual(out["travel"],min(cost(p,sample) for p in itertools.permutations("abc")))
        self.assertLess(out["travel"],out["original_travel"])
    def test_stable(self):
        self.assertEqual(solve({"keys":"cba","sample":"aaa"})["layout"],"cba")
    def test_single(self):
        self.assertEqual(solve({"keys":"x","sample":"xxx"})["travel"],0)
    def test_validation(self):
        for obj in [{},{"keys":"aa","sample":"aa"},{"keys":"abc","sample":"x"},{"keys":"abcdefg","sample":"a"}]:
            with self.assertRaises(ValueError): solve(obj)

class InterfaceTests(unittest.TestCase):
    def invoke(self, data):
        import subprocess,sys
        return subprocess.run([sys.executable,"app.py"],input=data,text=True,capture_output=True)
    def test_example(self):
        import json,pathlib
        data=pathlib.Path("example.json").read_text()
        result=self.invoke(data)
        self.assertEqual(result.returncode,0)
        self.assertEqual(json.loads(result.stdout),solve(json.loads(data)))
    def test_invalid_json(self):
        self.assertEqual(self.invoke("{").returncode,2)
    def test_oversize(self):
        self.assertEqual(self.invoke(" "*65537).returncode,2)
