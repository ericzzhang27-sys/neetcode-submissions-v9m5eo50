class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = {"(": ")", "[": "]", "{": "}"}
        
        for char in s:
            if char in map:  
                stack.append(char)
            else:
                if not stack:  
                    return False
                top= stack.pop()
                if map[top] != char:
                    return False
        
        return len(stack) == 0