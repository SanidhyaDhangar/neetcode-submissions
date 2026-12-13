from collections import deque


class Solution:
    def buildMatrix(
        self,
        k: int,
        rowConditions: list[list[int]],
        colConditions: list[list[int]],
    ) -> list[list[int]]:
        def topo_sort(conditions: list[list[int]]) -> list[int]:
            adj = [[] for _ in range(k + 1)]
            in_degree = [0] * (k + 1)

            for u, v in conditions:
                adj[u].append(v)
                in_degree[v] += 1

            queue = deque([i for i in range(1, k + 1) if in_degree[i] == 0])
            order = []

            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    in_degree[nxt] -= 1
                    if in_degree[nxt] == 0:
                        queue.append(nxt)

            return order if len(order) == k else []

        row_order = topo_sort(rowConditions)
        col_order = topo_sort(colConditions)

        if not row_order or not col_order:
            return []

        row_pos = {val: idx for idx, val in enumerate(row_order)}
        col_pos = {val: idx for idx, val in enumerate(col_order)}

        matrix = [[0] * k for _ in range(k)]
        for num in range(1, k + 1):
            matrix[row_pos[num]][col_pos[num]] = num

        return matrix