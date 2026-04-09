class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        left=0,0
        index=0
        if s=="":
            return True
        for right in range(len(t)):
            if t[right]==s[index]:
                left=right
                index+=1
                if index==len(s):
                    return True
        return False

