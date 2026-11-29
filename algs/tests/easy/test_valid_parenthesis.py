import unittest

from algs.easy.valid_parenthesis import Solution


class TestValidParenthesis(unittest.TestCase):
    def test_single_matching_pair(self):
        self.assertTrue(Solution().isValid("()"))

    def test_three_adjacent_matching_pairs(self):
        self.assertTrue(Solution().isValid("()[]{}"))

    def test_mismatched_closing_bracket(self):
        self.assertFalse(Solution().isValid("(]"))

    def test_correctly_nested_pairs(self):
        self.assertTrue(Solution().isValid("([])"))

    def test_pairs_closed_in_the_wrong_order(self):
        self.assertFalse(Solution().isValid("([)]"))


if __name__ == "__main__":
    unittest.main()
