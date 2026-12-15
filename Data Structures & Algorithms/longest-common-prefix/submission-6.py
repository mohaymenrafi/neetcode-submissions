class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = ""
        if not str:
            return result
        
        base = strs[0]
        for i in range(len(base)):
            c = base[i]
            for s in strs:
                if i >= len(s):
                    return result
                if s[i] != c:
                    return result
            result = result + c
        return result
