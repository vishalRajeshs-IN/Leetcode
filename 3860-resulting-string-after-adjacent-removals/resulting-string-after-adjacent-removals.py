class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        
        for ch in s:
            if stack:
                diff = abs(ord(ch) - ord(stack[-1]))
                # Adjacent in alphabet (diff == 1) or circular wrap-around ('a' and 'z', diff == 25)
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(ch)
            
        return "".join(stack)