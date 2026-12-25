class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        sDict = {}
        tDict = {}

        for i in s:
            if i not in sDict:
                sDict[i] = 1
            else:
                sDict[i] = sDict[i] + 1

        for i in t:
            if i not in tDict:
                tDict[i] = 1
            else:
                tDict[i] = tDict[i] + 1
        
        if tDict != sDict:
            return False
        return True
            
        
            

        