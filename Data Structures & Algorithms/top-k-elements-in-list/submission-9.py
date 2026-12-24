class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # {num : freq}
        # freq = [[numbers that have freq 1], [nums with freq2], ...]

        # return top freq

        counts = {}
        for num in nums:
            counts[num] = counts.get(num,0) + 1
        
        freq = [[] for i in range(len(nums) + 1)]

        for num, count in counts.items():
            freq[count].append(num)
        
        output = []
        for i in range(len(freq) - 1, -1, -1):
            for num in freq[i]:
                output.append(num)
                if len(output) == k:
                    return output

        return output
        
