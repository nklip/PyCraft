import unittest

from algs.easy.valid_anagram import Solution


class TestValidAnagram(unittest.TestCase):
    def test_anagram_and_nagaram_are_anagrams(self):
        self.assertTrue(Solution().isAnagram("anagram", "nagaram"))

    def test_rat_and_car_are_not_anagrams(self):
        self.assertFalse(Solution().isAnagram("rat", "car"))


if __name__ == "__main__":
    unittest.main()
