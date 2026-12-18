import unittest
from word_frequency_counter import count_words
class T(unittest.TestCase):
    def test_count(self):
        c = count_words("Cat cat dog. The cat!", stopwords=True)
        self.assertEqual(c["cat"], 3); self.assertNotIn("the", c)
if __name__ == "__main__": unittest.main()
