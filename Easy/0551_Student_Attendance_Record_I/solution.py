# Problem: 551. Student Attendance Record I
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/student-attendance-record-i/
# Video Explanation (Telugu): https://youtube.com/shorts/pf_cNnr8548
#
# Time Complexity: O(N) - scans the record string
# Space Complexity: O(1) - constant extra space


class Solution(object):
    def checkRecord(self, s):
        """
        :type s: str
        :rtype: bool
        """
        return s.count('A') < 2 and 'LLL' not in s


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.checkRecord("PPALLP"))  # Output: True
    print(sol.checkRecord("PPALLL"))  # Output: False
