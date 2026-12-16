# Problem: 3884. First Matching Character From Both Ends
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/first-matching-character-from-both-ends/
# Video Explanation (Telugu): https://youtu.be/rnpgSnDyUac
#
# Time Complexity: O(N) - scans up to the length of the string to find the first matching pair
# Space Complexity: O(1) - uses constant extra space


class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        for i in range(n):
            if s[i] == s[n - 1 - i]:
                return i
        return -1


# Example test run:
if __name__ == "__main__":
    sol = Solution()

    # Test 1
    s1 = "abcacbd"
    print(f"Test 1 -> {sol.firstMatchingIndex(s1)}")  # Output: 1

    # Test 2
    s2 = "abc"
    print(f"Test 2 -> {sol.firstMatchingIndex(s2)}")  # Output: 1

    # Test 3
    s3 = "abcdab"
    print(f"Test 3 -> {sol.firstMatchingIndex(s3)}")  # Output: -1
