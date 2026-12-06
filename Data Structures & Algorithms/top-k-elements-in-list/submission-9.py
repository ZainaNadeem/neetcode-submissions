class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        heap = []


#for pair in freq.items():
    #num = pair[0]
    #count = pair[1]
        for num, count in freq.items():
            if len(heap) < k:
                heapq.heappush(heap, (count, num))
            elif count > heap[0][0]: #heapreplace can be used too
                heapq.heappop(heap)

                heapq.heappush(heap, (count, num))
        return [number
        for frequency, number in heap]