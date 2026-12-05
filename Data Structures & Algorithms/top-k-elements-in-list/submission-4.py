class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
                    # dictionary for recording frequency of integer occurance
            # after recording we sort them by their values
            # return the k frequent key integers
            record = {}

            for i in nums:
                if i not in record:
                    record[i] = 1
                else:
                    record[i] += 1

            # at this stage -> record = {2:1, 4:3, 1:2}
            # now sort them based on their values
            # sorting a dictionary by it's values will convert it inot a list thats what sorting does
            sorting_record = sorted(record.items(), key=lambda item:item[1], reverse=True)
            # -> sorting_record = [(4,3),(1,2),(2,1)]
            result = []
            for key, value in sorting_record[:k]:
                result.append(key)
            return result

#print(Solution().topKFrequent([4, 1, 4, 2, 1, 4], 2))
        