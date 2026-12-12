# Problem: 709. To Lower Case
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/to-lower-case/
# Video Explanation (Telugu): https://youtube.com/shorts/ub_onyLIXp0
#
# Time Complexity: O(N) - scans each character in the string of length N once
# Space Complexity: O(N) - creates a new lowercase string of length N


class Solution(object):

    def toLowerCase(self, s):
        """
        :type s: str

        :rtype: str
        """
        return s.lower()


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.toLowerCase("Hello"))  # Output: "hello"
    print(sol.toLowerCase("LOVELY"))  # Output: "lovely"
