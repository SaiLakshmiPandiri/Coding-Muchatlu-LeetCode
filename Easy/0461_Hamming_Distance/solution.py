# Problem: 461. Hamming Distance
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/hamming-distance/
# Video Explanation (Telugu): https://youtube.com/shorts/vpjlmWYP_zQ
#
# Time Complexity: O(log M) - binary string conversion and bit count
# Space Complexity: O(log M) - stores binary string of x ^ y


class Solution(object):
    def hammingDistance(self, x, y):
        """
        :type x: int
        :type y: int
        :rtype: int
        """
        return bin(x ^ y).count('1')


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.hammingDistance(1, 4))  # Output: 2
    print(sol.hammingDistance(3, 1))  # Output: 1
