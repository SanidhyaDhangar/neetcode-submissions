import heapq


class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        heap = []
        for count, ch in ((-a, "a"), (-b, "b"), (-c, "c")):
            if count < 0:
                heapq.heappush(heap, (count, ch))

        res = []
        while heap:
            count1, ch1 = heapq.heappop(heap)
            if len(res) >= 2 and res[-1] == ch1 and res[-2] == ch1:
                if not heap:
                    break
                count2, ch2 = heapq.heappop(heap)
                res.append(ch2)
                count2 += 1  # closer to 0 (less negative)
                if count2 < 0:
                    heapq.heappush(heap, (count2, ch2))
                heapq.heappush(heap, (count1, ch1))
            else:
                res.append(ch1)
                count1 += 1
                if count1 < 0:
                    heapq.heappush(heap, (count1, ch1))

        return "".join(res)