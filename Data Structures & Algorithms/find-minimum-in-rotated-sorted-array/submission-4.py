class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        # binary search
        # l, m, r
        # 
        # if m < r: search to left of m; r = m - 1
        # if m > r: search to right of m; l = m + 1
        # when r == l return


        l, r = 0, len(nums) - 1
        m = (l+r)//2

        while l<=r:
            m = (l+r)//2
            right = nums[r]
            middle = nums[m]

            if middle < right:
                # target on left side
                r = m
            elif middle >= right:
                # target on right
                l = m + 1
            
        # last computed middle will be when l==r
        return middle