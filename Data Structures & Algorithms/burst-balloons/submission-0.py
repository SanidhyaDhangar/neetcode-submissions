from typing import List

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        arr = [1] + nums + [1]
        n = len(arr)
        dp = [[0] * n for _ in range(n)]

        # length is the gap between left and right boundaries
        for length in range(2, n):
            for left in range(n - length):
                right = left + length
                for k in range(left + 1, right):
                    coins = arr[left] * arr[k] * arr[right] + dp[left][k] + dp[k][right]
                    if coins > dp[left][right]:
                        dp[left][right] = coins

        return dp[0][n - 1]