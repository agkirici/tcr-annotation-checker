import unittest
from check import check_record


class CheckRecordTest(unittest.TestCase):
    def test_valid(self):
        record = {"cdr3": "CASSAAAGGYEQYF", "v_gene": "TRBV19*01", "j_gene": "TRBJ2-7", "hla": "HLA-A*02:01"}
        self.assertEqual(check_record(record), [])

    def test_not_reported_is_accepted(self):
        record = {"cdr3": "CAVAAAGNQFYF", "v_gene": "Not reported", "j_gene": "", "hla": "Not reported"}
        self.assertEqual(check_record(record), [])

    def test_problems(self):
        record = {"cdr3": "ASSF", "v_gene": "TRBJ2-7", "j_gene": "J2", "hla": "A2"}
        self.assertEqual(len(check_record(record)), 4)


if __name__ == "__main__":
    unittest.main()
