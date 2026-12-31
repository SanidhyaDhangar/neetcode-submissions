class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        min_dist = [float("inf")] * n
        min_dist[0] = 0
        visited = [False] * n
        total_cost = 0

        for _ in range(n):
            u = -1
            for i in range(n):
                if not visited[i] and (u == -1 or min_dist[i] < min_dist[u]):
                    u = i

            visited[u] = True
            total_cost += min_dist[u]

            ux, uy = points[u]
            for v in range(n):
                if not visited[v]:
                    vx, vy = points[v]
                    dist = abs(ux - vx) + abs(uy - vy)
                    if dist < min_dist[v]:
                        min_dist[v] = dist

        return total_cost