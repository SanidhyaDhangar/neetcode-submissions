class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        n = len(nums)
        if n == 1:
            return True
        if any(x == 1 for x in nums):
            return False

        parent = list(range(n))
        rank = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            rank[ra] += rank[rb]

        prime_first_idx = {}
        for idx, num in enumerate(nums):
            temp = num
            d = 2
            while d * d <= temp:
                if temp % d == 0:
                    if d in prime_first_idx:
                        union(prime_first_idx[d], idx)
                    else:
                        prime_first_idx[d] = idx
                    while temp % d == 0:
                        temp //= d
                d += 1
            if temp > 1:
                if temp in prime_first_idx:
                    union(prime_first_idx[temp], idx)
                else:
                    prime_first_idx[temp] = idx

        root = find(0)
        return all(find(i) == root for i in range(n))