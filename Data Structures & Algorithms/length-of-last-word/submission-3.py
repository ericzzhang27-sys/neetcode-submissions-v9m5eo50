class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        seenChar=False
        end=len(s)
        if len(s)==1 and s!=" ":
            return 1
        for i in range(len(s)-1,-1,-1):
            if s[i]!=" ":
                if seenChar==False:
                    end=i+1
                seenChar=True
            if i==0 or s[i]==" " and seenChar:
                return len(s[i+1:end])