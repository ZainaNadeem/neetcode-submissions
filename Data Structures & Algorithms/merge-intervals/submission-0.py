class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        # sort the intervals by their start
        # check if the second integer of the interval is bigger than the start of the next interval
        # if it is you merge,
        # if it is not then you append both the intervals into the resul

        #edge case
        if not intervals:
            return []

        intervals.sort()
        # add the first intervals & compare all the furture intervals against it
        result = [intervals[0]]

        #iterate through the intervals
        for i in range(1, len(intervals)):
            if (intervals[i][0]) <= (result[-1][1]):
                result[-1][1] = max(intervals[i][1], result[-1][1])
            else:
                result.append(intervals[i])

        return result

   

        
        