class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
            total = 0
            count = 0
            seen = {0: 1}

            for num in nums:
                total += num
                
                needed = total - k
                
                # Add how many times we've seen `needed`.
                count += seen.get(needed, 0)

                # Record one more occurrence of `total`.
                seen[total] = seen.get(total, 0) + 1
            return count
        