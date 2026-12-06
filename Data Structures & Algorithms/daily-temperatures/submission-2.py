class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
            stack = []
            answer = [0] * len(temperatures)

            #store the indices of temperature until you donot find 
            # bigger temperature than the current one
            # once you find the bigger temp you pop the one stored in the stack and subract from current index to store in answer
            # you keep poping until the number in the stack is larger than the current index

            for i, temp in enumerate(temperatures):
                while stack and temperatures[stack[-1]] < temp:
                    prev_number = stack.pop()
                    answer[prev_number] = (i - prev_number)
                stack.append(i)

            return answer
        