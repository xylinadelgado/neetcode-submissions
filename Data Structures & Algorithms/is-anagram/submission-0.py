class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
#Understand
        #inputs: String Arrays(s) and (t)
        #outputs: Boolean T or F
        #must contain equal chars in both strings
#Plan
    #1.def dictionaries for both strings
    #2.compare char counts
    #3.If char counts are equal print true
    #4.If they != return false
#Impliment
        countS = {}
        countT = {}
        for char in s:
            countS [char] = countS.get(char,0) +1;
        for char in t:
            countT [char] = countT.get(char,0) +1;
        if countS == countT:
            return True
        else:
            return False