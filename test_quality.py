import random
import unittest
from itertools import permutations
from app import solve

class Quality(unittest.TestCase):
    def test_random_samples_against_reference(self):
        rng = random.Random(19)
        for _ in range(40):
            sample = rng.choices("abcd", k=30)
            def reference(layout):
                return sum(abs(layout.index(a)-layout.index(b)) for a,b in zip(sample,sample[1:]))
            result = solve({"keys":"abcd","sample":"".join(sample)})
            self.assertEqual(result["travel"],min(map(reference,permutations("abcd"))))
            self.assertEqual(reference(result["layout"]),result["travel"])

    def test_capacity(self):
        result = solve({"keys":"abcdef","sample":"af"*25000})
        self.assertEqual(result["travel"],49999)
