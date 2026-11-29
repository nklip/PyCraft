# LeetCode 20: Valid Parentheses
# https://leetcode.com/problems/valid-parentheses/description/
# Task: Check whether a string containing only (), [], and {} is balanced.
# Each closing bracket must match the most recent unmatched opening bracket,
# and no brackets may remain unmatched after processing the string.
class Solution:
    # Time Complexity: O(n), allocating the stack and processing each bracket once.
    # Space Complexity: O(n), for the preallocated list used as a stack.
    # n = len(s); stack storage is allocated even if a mismatch is found early.
    def isValid(self, s: str) -> bool:
        temp_chars = [0] * len(s)
        temp_pos = 0

        for curr_ch in s:
            temp_chars[temp_pos] = curr_ch
            temp_pos += 1

            if temp_pos > 1:
                last_ch = temp_chars[temp_pos - 2]

                if last_ch == '(' and curr_ch == ')':
                    temp_pos -= 2
                elif last_ch == '{' and curr_ch == '}':
                    temp_pos -= 2
                elif last_ch == '[' and curr_ch == ']':
                    temp_pos -= 2

                if last_ch == '(' and (curr_ch == '}' or curr_ch == ']'):
                    return False
                elif last_ch == '{' and (curr_ch == ')' or curr_ch == ']'):
                    return False
                elif last_ch == '[' and (curr_ch == '}' or curr_ch == ')'):
                    return False

        return temp_pos == 0
