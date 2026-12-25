# Problem: 434. Number of Segments in a String
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/number-of-segments-in-a-string/
# Video Explanation (Telugu): https://youtube.com/shorts/YFg9pZ9c20g
#
# Time Complexity: O(N) - splits the string once
# Space Complexity: O(N) - stores the list of segments


class Solution(object):
    def countSegments(self, s):
        """
        :type s: str
        :rtype: int
        """
        return len(s.split())


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.countSegments("Hello, my name is John"))  # Output: 5
    print(sol.countSegments("Hello"))  # Output: 1
