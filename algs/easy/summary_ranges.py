# LeetCode 228: Summary Ranges
# https://leetcode.com/problems/summary-ranges/description/
# Task: Group a sorted list of unique integers into maximal consecutive ranges.
# Return the ranges in order, formatting a single value as "a" and a longer
# range as "a->b". An empty input produces an empty list.
class Solution:
    # Time Complexity: O(n), scanning once and formatting each completed range.
    # Space Complexity: O(k), for the returned ranges; O(1) auxiliary space.
    # n = len(nums); k <= n is the number of ranges. Each output string has
    # bounded length because the task's integers are signed 32-bit values.
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ranges = list()
        if nums is None or len(nums) == 0:
            return ranges

        start_value = nums[0]
        end_value = start_value

        for i in range(1, len(nums)):
            end = nums[i]
            if end == end_value + 1:
                end_value = end
            else:
                self.addRange(ranges, start_value, end_value)

                if i <= len(nums) - 1:
                    start_value = nums[i]
                    end_value = start_value

            # last action in cycle
            if i == len(nums) - 1:
                self.addRange(ranges, start_value, nums[i])
        if len(ranges) == 0:
            ranges.append(str(start_value))
        return ranges

    def addRange(self, ranges: list[int], start: int, end: int) -> None:
        if start == end:
            ranges.append(str(start))
        else:
            ranges.append(f'{start}->{end}')
