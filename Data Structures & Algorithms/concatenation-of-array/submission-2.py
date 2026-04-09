class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        num1=nums
        nums+=num1
        return nums