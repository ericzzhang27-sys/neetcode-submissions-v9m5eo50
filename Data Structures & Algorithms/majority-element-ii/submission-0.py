class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        mp={}
        res=[]
        for num in nums:
            if num not in mp:
                mp[num]=1
            else:
                mp[num]+=1
        for item in mp:
            if mp[item]>len(nums)//3:
                res.append(item)
        return res