# Problem: 520. Detect Capital
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/detect-capital/
# Video Explanation (Telugu): https://youtube.com/shorts/gpiXLRlKByw
#
# Time Complexity: O(N) - checks casing across the word
# Space Complexity: O(N) - capitalize() creates a new string


class Solution(object):
    def detectCapitalUse(self, word):
        """
        :type word: str
        :rtype: bool
        """
        return word.islower() or word.isupper() or word.capitalize() == word


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.detectCapitalUse("USA"))   # Output: True
    print(sol.detectCapitalUse("FlaG"))  # Output: False
