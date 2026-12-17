# Problem: 190. Reverse Bits
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/reverse-bits/
# Video Explanation (Telugu): https://youtube.com/shorts/0VVbjoTsne8
#
# Time Complexity: O(1) - fixed 32-bit representation
# Space Complexity: O(1) - fixed 32-bit string buffer


class Solution(object):
    def reverseBits(self, n):
        """
        :type n: int
        :rtype: int
        """
        binary = bin(n)[2:]

        if len(binary) < 32:
            extra = 32 - len(binary)
            binary = '0' * extra + binary

        return int(binary[::-1], 2)


if __name__ == "__main__":
    sol = Solution()
    print(sol.reverseBits(43261596))
