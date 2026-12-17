# Problem: 258. Add Digits
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/add-digits/
# Video Explanation (Telugu): https://youtube.com/shorts/8eulwhwuYnM?feature=share
#
# Time Complexity: O(1) - constant-time digital root formula
# Space Complexity: O(1) - constant extra space


class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        if num <= 9:
            return num
        return 1 + (num - 1) % 9


if __name__ == "__main__":
    sol = Solution()
    print(sol.addDigits(38))
    print(sol.addDigits(0))
