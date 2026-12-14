class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        compToJ = {}

        for i in range(len(nums)):
            comp = target - nums[i] #complement
            if comp in compToJ:
                return [compToJ[comp],i]
            
            compToJ[nums[i]] = i
        
