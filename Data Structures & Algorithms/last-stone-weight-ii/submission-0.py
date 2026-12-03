class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        total = sum(stones)
        target = total // 2
        dp = [False] * (target + 1)
        dp[0] = True

        for stone in stones:
            for s in range(target, stone - 1, -1):
                if dp[s - stone]:
                    dp[s] = True

        best = max(s for s in range(target + 1) if dp[s])
        return total - 2 * best