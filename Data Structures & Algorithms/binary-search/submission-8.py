class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l,r = 0, len(nums)-1

        while l<=r:
            mid = (r+l)//2
            # print(l,mid,r)
            num = nums[mid]
            if num == target:
                return mid
            elif num > target:
                r = mid - 1
            elif num < target:
                l = mid + 1

        return -1