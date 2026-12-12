# Problem: 1441. Build an Array With Stack Operations
# Difficulty: Medium
# LeetCode Link: https://leetcode.com/problems/build-an-array-with-stack-operations/
# Video Explanation (Telugu): YOUR_YOUTUBE_VIDEO_URL_HERE
#
# Time Complexity: O(M) - where M is target[-1] (at most N). Converting target to a set or checking max element takes O(len(target)).
# Space Complexity: O(1) - excluding the output operations list. If checking using a set, O(len(target)).


class Solution(object):

    def buildArray(self, target, n):
        """
        :type target: List[int]

        :type n: int

        :rtype: List[str]
        """
        stack = []
        target_set = set(target)  # O(1) lookup
        max_val = target[-1]  # target is strictly increasing

        for i in range(1, max_val + 1):
            if i in target_set:
                stack.append("Push")
            else:
                stack.extend(["Push", "Pop"])

        return stack


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.buildArray([1, 3], 3))  # Output: ["Push", "Push", "Pop", "Push"]
    print(sol.buildArray([1, 2, 3], 3))  # Output: ["Push", "Push", "Push"]
