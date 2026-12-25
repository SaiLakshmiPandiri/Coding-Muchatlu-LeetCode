# Problem: 1374. Generate a String With Characters That Have Odd Counts
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/generate-a-string-with-characters-that-have-odd-counts/
# Video Explanation (Telugu): https://youtube.com/shorts/qQhpijHBYjg
#
# Time Complexity: O(N) - builds string of length n
# Space Complexity: O(N) - output string


class Solution(object):
    def generateTheString(self, n):
        """
        :type n: int
        :rtype: str
        """
        if n % 2 != 0:
            return 'a' * n
        return ('a' * (n - 1)) + 'b'


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.generateTheString(4))  # Output: aaab
    print(sol.generateTheString(2))  # Output: ab
    print(sol.generateTheString(7))  # Output: aaaaaaa
