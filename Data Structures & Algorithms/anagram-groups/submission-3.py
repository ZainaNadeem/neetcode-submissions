class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:


        dic = {}
        answer = []

        for word in strs:
            sorted_word = "".join(sorted(word))

            if sorted_word in dic:
                dic[sorted_word].append(word)
            else:
                dic[sorted_word] = [word]

        for row in dic.values():
            answer.append(row)

        return answer