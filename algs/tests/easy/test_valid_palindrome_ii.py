import unittest

from algs.easy.valid_palindrome_ii import Solution


class TestValidPalindromeII(unittest.TestCase):
    def test_aba_is_already_a_palindrome(self):
        self.assertTrue(Solution().validPalindrome("aba"))

    def test_abca_can_become_a_palindrome_with_one_deletion(self):
        self.assertTrue(Solution().validPalindrome("abca"))

    def test_abc_requires_more_than_one_deletion(self):
        self.assertFalse(Solution().validPalindrome("abc"))


if __name__ == "__main__":
    unittest.main()
