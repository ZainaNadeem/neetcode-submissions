class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        track = set()
        window = deque()

        for i in nums: #[A,B,C,A]
            if i in track:
                return True
            track.add(i)
            window.append(i)

            if len(window) > k:
                old = window.popleft()
                track.remove(old)
        return False
        