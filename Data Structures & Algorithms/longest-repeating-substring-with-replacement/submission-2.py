class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        map={}
        left=0
        max_count=0
        for right in range(0,len(s)):
            if s[right] not in map:
                map[s[right]]=1
            else:
                map[s[right]]+=1
            while map and sum(map.values())-max(map.values())>k:
                map[s[left]]-=1
                left+=1
            max_count= max(max_count, right-left+1)
        
        return max_count
        
