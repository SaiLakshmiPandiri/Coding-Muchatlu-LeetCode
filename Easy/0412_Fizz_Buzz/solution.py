# Problem: 412. Fizz Buzz
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/fizz-buzz/
# Video Explanation (Telugu): https://youtu.be/iH43qX79D7s
#
# Time Complexity: O(N) - iterates from 1 to n once
# Space Complexity: O(N) - stores the resulting list of strings of size n


class Solution(object):
    def fizzBuzz(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res = []
        for i in range(1, n + 1):
            if i % 3 == 0 and i % 5 == 0:
                res.append("FizzBuzz")
            elif i % 3 == 0:
                res.append("Fizz")
            elif i % 5 == 0:
                res.append("Buzz")
            else:
                res.append(str(i))

        return res


# Example test run:
if __name__ == "__main__":
    sol = Solution()

    # Test 1
    print(f"Test 1 (n=3) -> {sol.fizzBuzz(3)}")  # Output: ["1", "2", "Fizz"]

    # Test 2
    print(f"Test 2 (n=5) -> {sol.fizzBuzz(5)}")  # Output: ["1", "2", "Fizz", "4", "Buzz"]

    # Test 3
    print(f"Test 3 (n=15) -> {sol.fizzBuzz(15)}")
