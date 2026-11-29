# LeetCode 125: Valid Palindrome
# https://leetcode.com/problems/valid-palindrome/description/
# Task: Return whether s reads the same forward and backward after ignoring
# non-alphanumeric characters and letter case. Keep letters and digits,
# lowercase the retained characters, and treat an empty result as a palindrome.
class Solution:
    # Time Complexity: O(n), filtering and joining characters, then comparing ends.
    # Space Complexity: O(n), for the temporary list and normalized string.
    # n = len(s); the task's input contains printable ASCII characters.
    def isPalindrome(self, s: str) -> bool:
        input = self.excludeNonAlphanumericCharacters(s)
        return self.isAlphanumericPalindrome(input)

    def excludeNonAlphanumericCharacters(self, s: str) -> bool:
        out = list()

        for ch in s:
            if ch.isalnum():
                out.append(ch.lower())
        return "".join(out)

    def isAlphanumericPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:

            if s[left] != s[right]:
                return False

            left += 1
            right -= 1

        return True
