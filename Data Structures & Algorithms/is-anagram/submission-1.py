class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tally1 = {}
        for letter in s:
            if letter in tally1:
                tally1[letter] = tally1[letter] + 1
            else:
                tally1[letter] = 1
        tally2 = {}
        for letter in t:
            if letter in tally2:
                tally2[letter] = tally2[letter] + 1
            else:
                tally2[letter] = 1
        return tally1 == tally2




        
    
