class Solution:
    def foo(self, x: str):
        tally = {}
        for letter in x:
            if letter in tally:
                tally[letter] = tally[letter] + 1
            else:
                tally[letter] = 1
        return tally

    def isAnagram(self, s: str, t: str) -> bool:
        return self.foo(s) == self.foo(t)


        
    
