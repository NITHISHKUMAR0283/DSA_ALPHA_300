class Solution(object):
    def longestArithSeqLength(self, nums):
        
        n = len(nums)
        dp = [ {} for _ in range(n)]
        longest = 1

        for i in range(n):
            for j in range(i):
                diff = nums[i]-nums[j]
                
                dp[i][diff] = dp[j].get(diff,1)+1
                
                if dp[i][diff]> longest:
                    longest = dp[i][diff]
        
        return longest
