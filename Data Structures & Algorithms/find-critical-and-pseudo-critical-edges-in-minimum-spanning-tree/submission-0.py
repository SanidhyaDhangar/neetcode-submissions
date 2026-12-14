from typing import List


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        self.components -= 1
        return True


class Solution:
    def findCriticalAndPseudoCriticalEdges(
        self, n: int, edges: List[List[int]]
    ) -> List[List[int]]:
        weighted_edges = [
            (w, u, v, idx) for idx, (u, v, w) in enumerate(edges)
        ]
        weighted_edges.sort()

        def build_mst(
            skip_idx: int = -1, force_idx: int = -1
        ) -> float:
            uf = UnionFind(n)
            total_weight = 0

            if force_idx != -1:
                u, v, w = edges[force_idx]
                if uf.union(u, v):
                    total_weight += w

            for w, u, v, idx in weighted_edges:
                if idx == skip_idx:
                    continue
                if uf.union(u, v):
                    total_weight += w

            return total_weight if uf.components == 1 else float("inf")

        base_mst_weight = build_mst()
        critical: List[int] = []
        pseudo_critical: List[int] = []

        for _, _, _, idx in weighted_edges:
            if build_mst(skip_idx=idx) > base_mst_weight:
                critical.append(idx)
            elif build_mst(force_idx=idx) == base_mst_weight:
                pseudo_critical.append(idx)

        return [critical, pseudo_critical]