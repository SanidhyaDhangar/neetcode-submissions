import heapq
from collections import defaultdict
from typing import List


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((v, t))

        dist = {node: float("inf") for node in range(1, n + 1)}
        dist[k] = 0

        min_heap = [(0, k)]  # (time_from_k, node)

        while min_heap:
            curr_time, u = heapq.heappop(min_heap)

            if curr_time > dist[u]:
                continue

            for v, weight in adj[u]:
                new_time = curr_time + weight
                if new_time < dist[v]:
                    dist[v] = new_time
                    heapq.heappush(min_heap, (new_time, v))

        max_time = max(dist.values())
        return -1 if max_time == float("inf") else int(max_time)