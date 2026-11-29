# LeetCode 242: Valid Anagram
# https://leetcode.com/problems/valid-anagram/description/
# Task: Return whether lowercase English strings s and t contain each letter
# the same number of times. Count letters from s and subtract those from t;
# equal lengths and zero remaining counts mean the strings are anagrams.
class Solution:
    # Time Complexity: O(n), counting characters once when lengths match.
    # Space Complexity: O(1), using a fixed array of 26 letter counts.
    # n = len(s); unequal string lengths are rejected in O(1) time.
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        array = [0] * 26

        for char_s, char_t in zip(s, t):
            array[ord(char_s) - ord("a")] += 1
            array[ord(char_t) - ord("a")] -= 1

        for c in array:
            if c != 0:
                return False
        return True
