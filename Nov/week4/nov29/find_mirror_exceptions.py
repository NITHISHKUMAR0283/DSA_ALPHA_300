class Solution(object):
    def rev(self,nums):
        reverse = 0
        last = nums%10
        while last==0:
            nums/=10
            last = nums%10
        while nums>0:
            reverse=reverse*10 + nums%10
            nums/=10
        return reverse
    def findMirrorException(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        unique = set(nums)
        for ele in unique:
            
            r = self.rev(ele)
            if r not in unique:
                return ele
        return -1
            