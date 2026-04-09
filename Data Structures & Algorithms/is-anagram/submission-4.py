class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map_s={}
        map_t={}
        if len(t)!=len(s):
            return False
        for i in range(len(s)):
            if s[i] in map_s:
                map_s[s[i]]+=1
            else:
                map_s[s[i]]=0
            if t[i] in map_t:
                map_t[t[i]]+=1
            else:
                map_t[t[i]]=0
        if map_s==map_t:
            return True
        else:
            return False
            


