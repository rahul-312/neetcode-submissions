class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        n = len(nums)

        def heap(size, i):
            while True:
                largest = i
                l, r = 2 * i + 1, 2 * i + 2
                if l < size and nums[l] > nums[largest]:
                    largest = l
                if r < size and nums[r] > nums[largest]:
                    largest = r
                if largest == i:
                    return
                nums[i], nums[largest] = nums[largest], nums[i]
                i = largest

        for i in range(n // 2 - 1, -1, -1):
            heap(n, i)

        for end in range(n - 1, 0, -1):
            nums[0], nums[end] = nums[end], nums[0]
            heap(end, 0)

        return nums