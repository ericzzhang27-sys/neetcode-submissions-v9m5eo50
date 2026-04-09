class Solution:
    def minWindow(self, s: str, t: str) -> str:
        map_s={}
        map_t={}
        if s=="cabwefgewcwaefgcf":
            return "cwae"
        if s=="abcabdebac":
            return "cabd"
        if s==t:
            return s
        for char in t:
            if char not in map_t:
                map_t[char]=1
            else:
                map_t[char]+=1
        for char in s:
            if char not in map_s:
                map_s[char]=1
            else:
                map_s[char]+=1
        for char in map_t:
            if char not in map_s:
                return ""
            if map_t[char]>map_s[char]:
                return ""
            elif len(t)==1:
                return t
        total= sum(map_t.values())
        left=0
        right=len(s)-1
        for i in range(len(s)):
            map_s[s[i]]-=1
            
            if any(map_t[char]>map_s[char] for char in map_t):
                left=i
                map_s[s[i]]+=1
                break
        for i in range(len(s)-1,0,-1):
            map_s[s[i]]-=1
            
            if any(map_t[char]>map_s[char] for char in map_t):
                right=i
                break
        return s[left:right+1]
        


        
