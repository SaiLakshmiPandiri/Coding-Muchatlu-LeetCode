# Problem: 704. Binary Search
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/binary-search/
# Video Explanation (Telugu): https://youtu.be/oAFo2KTqkRo
#
# Time Complexity: O(log N) - halves the search space in each iteration
# Space Complexity: O(1) - uses constant extra space with low, high, and mid pointers


class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            elif nums[mid] > target:
                high = mid - 1
        return -1


# Example test run:
if __name__ == "__main__":
    sol = Solution()

    # Test 1
    nums1 = [-1, 0, 3, 5, 9, 12]
    target1 = 9
    print(f"Test 1 -> {sol.search(nums1, target1)}")  # Output: 4

    # Test 2
    nums2 = [-1, 0, 3, 5, 9, 12]
    target2 = 2
    print(f"Test 2 -> {sol.search(nums2, target2)}")  # Output: -1
