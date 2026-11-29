class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left = right = res = 0

        while right < len(prices):
            res = max(res, prices[right]-prices[left])
            if prices[left] > prices[right]:
                left+=1 
            else:
                right +=1 
        
        
        return res
                