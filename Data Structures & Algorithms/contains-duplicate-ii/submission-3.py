class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        track = {}

        for i in range (len(nums)):

            if nums[i] in track and i - track[nums[i]] <= k:
                return True
            else:
                track[nums[i]] = i # A : 0
        return False

