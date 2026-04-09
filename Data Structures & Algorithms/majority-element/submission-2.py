class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        map={}
        l=len(nums)//2+1
        if len(nums)==1:
            return nums[0]
        for num in nums:
            if num not in map:
                map[num]=1
            else:
                map[num]+=1
                if map[num]==l:
                    return num