# Problem: 231. Power of Two
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/power-of-two/
# Video Explanation (Telugu): https://youtube.com/shorts/ErbUDiJvtRs?feature=share
#
# Time Complexity: O(1) - single bitwise check
# Space Complexity: O(1) - constant extra space


class Solution(object):
    def isPowerOfTwo(self, n):
        """
        :type n: int
        :rtype: bool
        """
        return n > 0 and (n & (n - 1)) == 0


if __name__ == "__main__":
    sol = Solution()
    print(sol.isPowerOfTwo(1))
    print(sol.isPowerOfTwo(16))
    print(sol.isPowerOfTwo(3))
