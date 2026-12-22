class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # (0,0,1,2,...) : [word1, word2]

        result = {}

        for word in strs:
            order = [0] * 26

            for ltr in word:
                rank = ord(ltr) - ord("a")

                order[rank] += 1
            orderTuple = tuple(order)
            
            if orderTuple in result:
                result[orderTuple].append(word)
            else:
                result[orderTuple] = [word]
        
        return list(result.values())