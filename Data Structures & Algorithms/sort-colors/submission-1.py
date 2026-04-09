class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        m = {
            0: 0,
            1: 0,
            2: 0
            }
        for num in nums:
            m[num]+=1
        i=0
        
        for color in range(3):
            while m[color]>0:
                nums[i]=color
                m[color]-=1
                i+=1
