class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        res ="" 
        i = 0
        while i < len(strs[0]):
            cur = strs[0][i]
            for j in range(len(strs)):
                if i+1 > len(strs[j]):
                    return res
                if cur != strs[j][i]:
                    return res
            
            res += cur
            i+=1 
        
        return res    