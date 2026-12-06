class Solution:
    def resultingString(self, s: str) -> str:
        res = []
        
        for c in s:
            if res and (ord(c) - ord(res[-1])) % 26 in (1, 25):
                res.pop()
            else:
                res.append(c)
        
        return "".join(res)