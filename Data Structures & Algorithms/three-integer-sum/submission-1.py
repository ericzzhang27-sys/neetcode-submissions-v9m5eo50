class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        l=[]
        for i, num in enumerate(nums):
            left=i+1
            right=len(nums)-1
            while right>left:
                total = num+nums[left]+nums[right]
                if total<0:
                    left+=1
                elif total>0:
                    right-=1
                else:
                    l.append([nums[i],nums[left],nums[right]])
                    left += 1
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
        unique_tuples = set(tuple(inner_list) for inner_list in l)
        l = [list(inner_tuple) for inner_tuple in unique_tuples]
        return l
                