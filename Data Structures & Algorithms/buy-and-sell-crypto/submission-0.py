class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheap=9999
        maxp=0
        for price in prices:
            cheap=min(cheap,price)
            maxp=max(maxp,price-cheap)
        return maxp