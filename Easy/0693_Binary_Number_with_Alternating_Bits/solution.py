# Problem: 693. Binary Number with Alternating Bits
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/binary-number-with-alternating-bits/
# Video Explanation (Telugu): https://youtube.com/shorts/y1TniPV1yLM
#
# Time Complexity: O(log N) - inspects binary representation of n
# Space Complexity: O(log N) - stores binary string of n


class Solution(object):
    def hasAlternatingBits(self, n):
        """
        :type n: int
        :rtype: bool
        """
        return bin(n).count('11') == 0 and bin(n).count('00') == 0


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.hasAlternatingBits(5))   # Output: True
    print(sol.hasAlternatingBits(7))   # Output: False
    print(sol.hasAlternatingBits(11))  # Output: False
