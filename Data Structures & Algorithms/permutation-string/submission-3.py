class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sorted_s1=sorted(s1)
        left=0
        for right in range(len(s1)-1,len(s2)):
            if sorted(s2[left:right+1])==sorted_s1:
                return True
            else:
                left+=1
        return False
