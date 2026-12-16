# Problem: 1859. Sorting the Sentence
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/sorting-the-sentence/
# Video Explanation (Telugu): https://youtu.be/0hNMw-NGsZI
#
# Time Complexity: O(N log N) or O(N) - sorting/placing up to 9 words across a string of length N
# Space Complexity: O(N) - stores split and sorted word lists


class Solution(object):
    def sortSentence(self, s):
        """
        :type s: str
        :rtype: str
        """
        s = s.split()
        temp = list(i[::-1] for i in s)
        temp.sort()
        for idx, i in enumerate(temp):
            temp[idx] = i[:0:-1]
        return ' '.join(temp)


# Example test run:
if __name__ == "__main__":
    sol = Solution()

    # Test 1
    s1 = "is2 sentence4 This1 a3"
    print(f"Test 1 -> '{sol.sortSentence(s1)}'")  # Output: "This is a sentence"

    # Test 2
    s2 = "Myself2 Me1 I4 and3"
    print(f"Test 2 -> '{sol.sortSentence(s2)}'")  # Output: "Me Myself and I"
