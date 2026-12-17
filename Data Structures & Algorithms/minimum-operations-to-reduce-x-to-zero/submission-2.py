class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
            target = sum(nums) - x
            #Whenever x > sum(nums), we know immediately that no valid solution exists.
            if sum(nums) < x:
                return -1
            left = 0
            window_sum = 0
            max_length = -1

            for right in range(len(nums)):
                window_sum += nums[right]
                #shrink window
                #window should be all the nums that equals target
                #remaining numbers are going to equal x
                #if or while: use while cause removing one integer may not be enough
                while window_sum > target:
                    window_sum -= nums[left]
                    left+= 1

                if window_sum == target:
                    #max_length = #number of integers in the left & right
                    max_length = max(max_length, right - left + 1)

            if max_length != -1:
                #return #you found the numbers that equals the target, now remaining elements length equals x
                return len(nums) - max_length
            else:
                return -1
        
