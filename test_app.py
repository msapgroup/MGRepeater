import unittest
from app import frequencies
class FrequencyTests(unittest.TestCase):
    def test_all_pairs(self):
        for c in range(15,23):
            f=frequencies(c)
            self.assertAlmostEqual(f["rx"]-f["tx"],5)
        self.assertEqual(frequencies(15),{"rx":467.55,"tx":462.55})
        self.assertEqual(frequencies(22),{"rx":467.725,"tx":462.725})
    def test_invalid(self):
        for c in (14,23,True,"21",21.0,None):
            with self.assertRaises(ValueError):
                frequencies(c)
if __name__=="__main__":
    unittest.main()
