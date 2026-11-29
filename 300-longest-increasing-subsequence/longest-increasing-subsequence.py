class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        dp = [1] * (len(nums))

        for i in range(len(nums)):
            for j in range(i, len(nums)):
                if nums[j] > nums[i] and dp[i] >= dp[j]:
                    dp[j]+=1 
        
        return max(dp)