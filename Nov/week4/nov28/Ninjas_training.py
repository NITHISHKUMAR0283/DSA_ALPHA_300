from typing import *

  
def ninjaTraining(n: int, points: List[List[int]]) -> int:

    dp = [[0 for _ in range(3)]for _ in range(n)]

    dp[n-1][0]=points[n-1][0]
    dp[n-1][1]=points[n-1][1]
    dp[n-1][2]=points[n-1][2]

    for i in range(n-2,-1,-1):
        dp[i][0] = points[i][0]+max(dp[i+1][1],dp[i+1][2])
        dp[i][1] = points[i][1]+max(dp[i+1][0],dp[i+1][2])
        dp[i][2] = points[i][2]+max(dp[i+1][0],dp[i+1][1])    
    return max(dp[0])