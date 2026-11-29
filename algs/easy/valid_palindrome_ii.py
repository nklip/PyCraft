# LeetCode 680: Valid Palindrome II
# https://leetcode.com/problems/valid-palindrome-ii/description/
# Task: Return whether a lowercase English string can become a palindrome by
# deleting at most one character. At the first mismatched pair, check the
# remaining substring after removing either end; no deletion is also allowed.
class Solution:
    # Time Complexity: O(n), scanning ends and checking up to two copied candidates.
    # Space Complexity: O(n), for the candidate strings created at a mismatch.
    # n = len(s); substring slicing and concatenation allocate new strings.
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left <= right:
            left_ch = s[left]
            right_ch = s[right]

            if left_ch != right_ch:
                left_str = self.excludeIndexOf(s, left, right, left)
                right_str = self.excludeIndexOf(s, left, right, right)

                is_palindrome = self.isPalindrome(left_str)
                if is_palindrome:
                    return True
                return self.isPalindrome(right_str)

            left += 1
            right -= 1
        return True

    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left <= right:
            if s[left] != s[right]:
                return False

            left += 1
            right -= 1

        return True

    def excludeIndexOf(self, s: str, left: int, right: int, exclude: int) -> str:
        return s[left:exclude] + s[exclude + 1:right + 1]
