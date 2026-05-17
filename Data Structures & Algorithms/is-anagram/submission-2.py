class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #we need to check the length: 
        if len(s) != len(t):
            return False
        else:
            countS , countT ={},{}
            for char in s:
                if char in countS:
                    countS[char] +=1
                else: 
                    countS[char] =1
            for char in t:
                if char in countT:
                    countT[char] +=1
                else: 
                    countT[char] =1
            return countS == countT

