class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ri=-1
        li=0
        right=numbers[ri]
        left=numbers[li]
        while right+left!=target:
            if right+left>target:
                ri-=1
                right=numbers[ri]
            if right+left<target:
                li+=1
                left=numbers[li]
        return [li+1,ri+len(numbers)+1]
        
            
