# Problem: 1556. Thousand Separator
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/thousand-separator/
# Video Explanation (Telugu): https://youtube.com/shorts/z-toWhiNixs
#
# Time Complexity: O(log10 N) - formats digits and replaces commas
# Space Complexity: O(log10 N) - formatted output string


class Solution:
    def thousandSeparator(self, n: int) -> str:
        return f"{n:,}".replace(",", ".")


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.thousandSeparator(987))   # Output: "987"
    print(sol.thousandSeparator(1234))  # Output: "1.234"
