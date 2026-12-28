class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        running_sum = 0
        best_length = float("inf") #minimal
        left = 0

        for right in range(len(nums)):
            running_sum += nums[right]
            while running_sum >= target:
                best_length = min(best_length, right-left+1)
                running_sum -= nums[left]
                left += 1
        return 0 if best_length == float('inf') else best_length

        



        

        