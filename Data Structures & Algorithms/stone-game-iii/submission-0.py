from typing import List


class Solution:

    def stoneGameIII(self, stoneValue: List[int]) -> str:
        n = len(stoneValue)
        # dp[i] = max score difference (current player - opponent) starting at index i
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            taken = 0
            best = float("-inf")
            for k in range(1, 4):
                if i + k <= n:
                    taken += stoneValue[i + k - 1]
                    best = max(best, taken - dp[i + k])
            dp[i] = best

        if dp[0] > 0:
            return "Alice"
        elif dp[0] < 0:
            return "Bob"
        return "Tie"