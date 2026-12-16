# Problem: 1528. Shuffle String
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/shuffle-string/
# Video Explanation (Telugu): https://youtu.be/H0X56pRTlYo
#
# Time Complexity: O(N^2) - for each index i in range(N), indices.index(i) scans the list
# Space Complexity: O(N) - builds and returns a new string of length N


class Solution(object):
    def restoreString(self, s, indices):
        """
        :type s: str
        :type indices: List[int]
        :rtype: str
        """
        res = ''
        for i in range(len(s)):
            res += s[indices.index(i)]
        return res


# Example test run:
if __name__ == "__main__":
    sol = Solution()

    # Test 1
    s1 = "codeleet"
    indices1 = [4, 5, 6, 7, 0, 2, 1, 3]
    print(f"Test 1 -> '{sol.restoreString(s1, indices1)}'")  # Output: "leetcode"

    # Test 2
    s2 = "abc"
    indices2 = [0, 1, 2]
    print(f"Test 2 -> '{sol.restoreString(s2, indices2)}'")  # Output: "abc"
