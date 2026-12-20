class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countS = {}
        if len(s) != len(t):
            return False
        for i in s:
            if i not in countS:
                countS[i] = 1            
            else:
                countS[i] += 1
        for j in t:
            if j not in countS:
                return False
            else:
                if(countS[j] == 1):
                    del countS[j]
                elif(countS[j] > 1):
                    countS[j] -= 1
        return countS == {}

                




        