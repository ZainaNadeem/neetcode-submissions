class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        if k < 0:
            return False


        #while the values of both pointers are same
        #check if they are atmost k indices apart
        for left in range(len(nums)):
            right = left + 1

            while right < len(nums) and right - left <= k:
                if nums[left] == nums[right]:
                    return True
                else:
                    right +=1

        return False
        