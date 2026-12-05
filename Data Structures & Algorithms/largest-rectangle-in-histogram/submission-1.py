class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # n = len(heights)
        # max_area = 0

        # for i in range(n):
        #     min_height = heights[i]

        #     for j in range(i, n):
        #         min_height = min(min_height, heights[j])

        #         width = j - i + 1
        #         area = min_height * width

        #         max_area = max(max_area, area)

        # return max_area
        stack = []
        max_area = 0

        for i, h in enumerate(heights):
            start = i

            while stack and stack[-1][1] > h:
                index, height = stack.pop()

                area = height * (i - index)
                max_area = max(max_area, area)

                start = index

            stack.append((start, h))

        for index, height in stack:
            area = height * (len(heights) - index)
            max_area = max(max_area, area)

        return max_area