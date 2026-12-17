# Problem: 136. Single Number
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/single-number/
# Video Explanation (Telugu): https://youtube.com/shorts/RNB8iHibkFY?feature=share
#
# Time Complexity: O(N^2) - iterates through unique elements and calls count() on nums
# Space Complexity: O(N) - set(nums) stores unique elements


class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in set(nums):
            if nums.count(i) == 1:
                return i


if __name__ == "__main__":
    sol = Solution()
    print(sol.singleNumber([2, 2, 1]))
    print(sol.singleNumber([4, 1, 2, 1, 2]))
