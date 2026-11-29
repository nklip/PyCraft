import unittest

from algs.easy.summary_ranges import Solution


class TestSummaryRanges(unittest.TestCase):
    def test_two_ranges_followed_by_a_single_number(self):
        nums = [0, 1, 2, 4, 5, 7]
        self.assertEqual(Solution().summaryRanges(nums), ["0->2", "4->5", "7"])

    def test_alternating_single_numbers_and_ranges(self):
        nums = [0, 2, 3, 4, 6, 8, 9]
        self.assertEqual(Solution().summaryRanges(nums), ["0", "2->4", "6", "8->9"])


if __name__ == "__main__":
    unittest.main()
