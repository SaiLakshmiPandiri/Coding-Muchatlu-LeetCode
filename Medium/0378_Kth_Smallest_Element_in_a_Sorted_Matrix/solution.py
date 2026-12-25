# Problem: 378. Kth Smallest Element in a Sorted Matrix
# Difficulty: Medium
# LeetCode Link: https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/
# Video Explanation (Telugu): https://youtube.com/shorts/cnQsX5xdLSo
#
# Time Complexity: O(N^2 log N) - flattens an N x N matrix and sorts it
# Space Complexity: O(N^2) - stores all matrix elements in a list


class Solution(object):
    def kthSmallest(self, matrix, k):
        """
        :type matrix: List[List[int]]
        :type k: int
        :rtype: int
        """
        res = []
        for row in matrix:
            res.extend(row)

        return sorted(res)[k - 1]


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    print(sol.kthSmallest([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8))  # Output: 13
    print(sol.kthSmallest([[-5]], 1))  # Output: -5
