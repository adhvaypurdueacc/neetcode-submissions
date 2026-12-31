class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tally1 = foo(s)
        tally2 = foo(t)
        return tally1 == tally2

def foo(x: str):
    tally = {}
    for letter in x:
        if letter in tally:
            tally[letter] = tally[letter] + 1
        else:
            tally[letter] = 1
    return tally



        
    
