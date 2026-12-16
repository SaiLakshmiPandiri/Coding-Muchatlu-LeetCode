# Problem: 151. Reverse Words in a String
# Difficulty: Medium
# LeetCode Link: https://leetcode.com/problems/reverse-words-in-a-string/
# Video Explanation (Telugu): https://youtube.com/shorts/-JkZQOnx0oU
#
# Time Complexity: O(N) - splitting, reversing, and joining N characters takes linear time
# Space Complexity: O(N) - stores the list of words and the resulting joined string


class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        return ' '.join(reversed(s.split()))


# Example test run:
if __name__ == "__main__":
    sol = Solution()

    # Test 1
    s1 = "the sky is blue"
    print(f"Test 1 -> '{sol.reverseWords(s1)}'")  # Output: "blue is sky the"

    # Test 2
    s2 = "  hello world  "
    print(f"Test 2 -> '{sol.reverseWords(s2)}'")  # Output: "world hello"

    # Test 3
    s3 = "a good   example"
    print(f"Test 3 -> '{sol.reverseWords(s3)}'")  # Output: "example good a"
