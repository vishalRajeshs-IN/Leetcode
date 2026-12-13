class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        
        for i in range(1, len(res), 2):
            # Shift the previous character (res[i - 1]) by the integer value of res[i]
            res[i] = chr(ord(res[i - 1]) + int(res[i]))
            
        return "".join(res)     