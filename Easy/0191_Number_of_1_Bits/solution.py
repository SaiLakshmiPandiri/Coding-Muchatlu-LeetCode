# Problem: 191. Number of 1 Bits
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/number-of-1-bits/
# Video Explanation (Telugu): https://youtube.com/shorts/sEvAFZK-FvM?feature=share
#
# Time Complexity: O(log N) or O(1) for fixed-width integers - converts number to binary string and counts '1's
# Space Complexity: O(log N) or O(1) - binary string representation


class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        return bin(n).count('1')


if __name__ == "__main__":
    sol = Solution()
    print(sol.hammingWeight(11))
    print(sol.hammingWeight(128))
