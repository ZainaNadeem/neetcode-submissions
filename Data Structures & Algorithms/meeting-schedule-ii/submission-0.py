"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        rooms = []

        for interval in sorted(intervals, key=lambda x: x.start):
            # If the earliest room is free, remove its old end time.
            if rooms and interval.start >= rooms[0]:
                heapq.heappop(rooms)
            
            # Record when the room assigned to this meeting will be free.
            heapq.heappush(rooms,interval.end)

        return len(rooms)
        