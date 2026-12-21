class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0: 1}
        count = 0
        running_total = 0

        for num in nums:
            running_total += num
            needed = running_total - k

            if needed in seen:
                count += seen[needed]

            seen[running_total] = seen.get(running_total, 0) + 1

        return count
