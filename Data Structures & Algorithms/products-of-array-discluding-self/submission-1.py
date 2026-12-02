class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # this hit TLE 
        # n = len(nums)
        # res = []
        # for i in range(n):
        #     product = 1
        #     for j in range(n):
        #         if j != i:
        #             product *= nums[j]
        #     res.append(product)
        # return res

        n = len(nums)
        res = [1] * n

        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]

        return res