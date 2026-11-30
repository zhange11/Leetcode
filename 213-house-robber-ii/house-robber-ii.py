class Solution:
    def rob(self, nums: list[int]) -> int:
        def steal(nums):
            dp = [0]*len(nums)
            if len(nums) == 1:
                return nums[0]
            elif len(nums) == 2:
                return max(nums[0], nums[1])
            elif len(nums) == 3:
                return max(nums[0]+nums[2], nums[1])
            else:
                dp[0], dp[1], dp[2] = nums[0], nums[1], max(nums[0]+nums[2], nums[1])
                for i in range(3,len(nums)):
                    dp[i] = max(nums[i]+dp[i-2], nums[i]+dp[i-3])
            
            return max(dp[len(nums)-1],dp[len(nums)-2])

        if len(nums) == 1:
            return nums[0]

        n = len(nums)
        first = nums[0:n-1]
        second = nums[1:n]

        return max(steal(first), steal(second))
    
        