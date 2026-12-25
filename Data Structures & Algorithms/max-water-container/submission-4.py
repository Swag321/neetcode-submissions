class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l,r = 0, len(heights) - 1

        area = 0
        mxArea = 0

        while l<r:
            area = min(heights[l], heights[r]) * (r-l)

            mxArea = max(area, mxArea)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return mxArea