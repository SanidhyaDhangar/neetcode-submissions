from typing import List


class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        suffix = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]

        memo = {}

        def dp(i: int, m: int) -> int:
            if i == n:
                return 0
            if i + 2 * m >= n:
                return suffix[i]
            if (i, m) in memo:
                return memo[(i, m)]

            best = 0
            for x in range(1, 2 * m + 1):
                if i + x > n:
                    break
                opponent = dp(i + x, max(m, x))
                best = max(best, suffix[i] - opponent)

            memo[(i, m)] = best
            return best

        return dp(0, 1)