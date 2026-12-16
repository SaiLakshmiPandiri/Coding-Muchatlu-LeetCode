# Problem: 771. Jewels and Stones
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/jewels-and-stones/
# Video Explanation (Telugu): [Watch on YouTube](https://youtu.be/VIDEO_ID)
#
# Time Complexity: O(J * S) where J is length of jewels and S is length of stones
# Space Complexity: O(1) - auxiliary space used


class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        res = 0
        for i in jewels:
            res += stones.count(i)

        return res


# Example test run:
if __name__ == "__main__":
    sol = Solution()

    # Test 1
    jewels1 = "aA"
    stones1 = "aAAbbbb"
    print(f"Test 1 -> Jewels found: {sol.numJewelsInStones(jewels1, stones1)}")  # Output: 3

    # Test 2
    jewels2 = "z"
    stones2 = "ZZ"
    print(f"Test 2 -> Jewels found: {sol.numJewelsInStones(jewels2, stones2)}")  # Output: 0
