class Solution(object):
    def simulateArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """

        n = len(nums)
        ori = []
        for _ in range(k):
            ori[:] = nums[:]
            for i in range(n):
                if i>0 and nums[i]>nums[i-1]:
                    ori[i]+=1
                if i<n-1 and  nums[i]<=nums[i+1]:
                    ori[i]-=1
            nums[:]=ori[:]
        return nums