class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        map={}
        if len(nums)==0:
            return 0
        nums=sorted(nums)
        for num in nums:
            if num-1 in map:
                map[num]=map[num-1]+1
            elif num not in map:
                map[num]=1
            elif num in map:
                continue
        return max(map.values())                

