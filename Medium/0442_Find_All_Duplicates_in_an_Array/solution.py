# Problem: 442. Find All Duplicates in an Array
# Difficulty: Medium
# LeetCode Link: https://leetcode.com/problems/find-all-duplicates-in-an-array/
# Video Explanation (Telugu): https://youtube.com/shorts/sOEPiGSQaH0
#
# Time Complexity: O(N) - single pass through nums
# Space Complexity: O(N) - stores seen elements in a set


class Solution(object):
    def findDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        seen = set()
        res = []

        for num in nums:
            if num in seen:
                res.append(num)
            else:
                seen.add(num)

        return res


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.findDuplicates([4, 3, 2, 7, 8, 2, 3, 1]))  # Output: [2, 3]
    print(sol.findDuplicates([1, 1, 2]))  # Output: [1]
    print(sol.findDuplicates([1]))  # Output: []
