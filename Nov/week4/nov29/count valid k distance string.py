class Solution(object):
    def countValidStrings(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        result = 1
        MOD = 10**9+7
        for i in range(k):
            result=(result*26)%MOD
        for j in range(n-k):
            result=(result*25)%MOD
        return result 