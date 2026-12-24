import heapq
from typing import List


class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        # Sort meetings by original start time
        meetings.sort(key=lambda m: m[0])

        # Min-heap of available room numbers
        free_rooms = list(range(n))
        heapq.heapify(free_rooms)

        # Min-heap of busy rooms: (end_time, room_number)
        busy_rooms = []

        # Count of meetings held in each room
        count = [0] * n

        for start, end in meetings:
            duration = end - start

            # Release all rooms that have finished by `start`
            while busy_rooms and busy_rooms[0][0] <= start:
                _, room = heapq.heappop(busy_rooms)
                heapq.heappush(free_rooms, room)

            if free_rooms:
                room = heapq.heappop(free_rooms)
                new_end = end
            else:
                # Delay meeting until the earliest finishing room becomes free
                earliest_end, room = heapq.heappop(busy_rooms)
                new_end = earliest_end + duration

            heapq.heappush(busy_rooms, (new_end, room))
            count[room] += 1

        # Return room with max count; tie-breaker is smallest index
        best_room = 0
        for room in range(1, n):
            if count[room] > count[best_room]:
                best_room = room
        return best_room