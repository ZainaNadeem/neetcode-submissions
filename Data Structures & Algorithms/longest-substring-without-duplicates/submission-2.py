class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
            # I will iterate through the lengthOfLongestSubstring
    # example abcb
    # I add a to my deque and set
    # the set helps to identify when I should pop from the deque
    # so at each iteration I check whether that alpahabet already exists in the set
    # if it does, it's time to pop the deque and add the new alphabet at the end
    # whenever I pop before that I record our best length of the deque so far
        window = set()
        dcue = deque()
        best_length = 0

        for alph in s:
            while alph in window:
                oldest = dcue.popleft()
                window.remove(oldest)

            dcue.append(alph)
            window.add(alph)

            # record the best length so far
            length_dcue = len(dcue)
            if length_dcue > best_length:
                best_length = length_dcue

        return best_length
