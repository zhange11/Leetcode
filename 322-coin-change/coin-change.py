class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float(inf)]*(amount+1)
        dp[0] = 0
        
        for i in range(amount+1):
            for j in range(len(coins)):
                if coins[j] + i <= amount and dp[i]!= -1: 
                    dp[coins[j] + i] = min(dp[i] + 1, dp[coins[j]+i])
        
        if dp[amount] != float(inf):
            return dp[amount]
        else:
            return -1
        
            
            
                
            
        

                
            
        