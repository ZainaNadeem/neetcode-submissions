class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        left = 0
        best_length = 0

        for right, alph in enumerate(s):
            while alph in window:
                window.remove(s[left])
                left += 1

            window.add(alph)
            best_length = max(best_length, right - left + 1)
        return best_length
        