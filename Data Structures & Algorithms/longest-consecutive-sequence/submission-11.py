class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        numSet = set(nums)
        sequenceLength = 1
        maxLength = sequenceLength
        
        for num in numSet:
            if num-1 in numSet:
                # not the start of the sequence
                continue
            else:
                #start of the sequence
                while num+sequenceLength in numSet:
                    sequenceLength += 1
            # record running max
            maxLength = max(maxLength, sequenceLength)
            # reset running length to 1
            sequenceLength = 1
        
        return maxLength
