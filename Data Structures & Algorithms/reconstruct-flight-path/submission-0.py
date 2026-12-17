class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = {}
        for u, v in tickets:
            graph.setdefault(u, []).append(v)

        for u in graph:
            graph[u].sort(reverse=True)

        route = []

        def dfs(airport: str) -> None:
            while graph.get(airport):
                nxt = graph[airport].pop()
                dfs(nxt)
            route.append(airport)

        dfs("JFK")
        return route[::-1]