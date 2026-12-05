class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #lets go with the BF approach
        # n = len(temperatures)
        # result = [0] * n

        # for i in range(n):
        #     for j in range(i + 1, n):
        #         if temperatures[j] > temperatures[i]:
        #             result[i] = j - i
        #             break

        # return result
        n = len(temperatures)
        result = [0] * n
        stack = []

        for i in range(n):

            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()
                result[prev] = i - prev

            stack.append(i)

        return result