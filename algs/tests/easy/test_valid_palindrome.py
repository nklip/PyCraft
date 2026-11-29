import unittest

from algs.easy.valid_palindrome import Solution


class TestValidPalindrome(unittest.TestCase):
    def test_palindrome_with_mixed_case_spaces_and_punctuation(self):
        self.assertTrue(Solution().isPalindrome("A man, a plan, a canal: Panama"))

    def test_race_a_car_is_not_a_palindrome(self):
        self.assertFalse(Solution().isPalindrome("race a car"))

    def test_single_space_is_a_palindrome(self):
        self.assertTrue(Solution().isPalindrome(" "))


if __name__ == "__main__":
    unittest.main()
