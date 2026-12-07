
import heapq

class Solution:
    def sortArray(self, nums, pre, cost):

        heap = []

        start = tuple(nums)
        target = tuple(sorted(nums))

        heapq.heappush(heap, (0, start))

        distance = {}
        distance[start] = 0

        while heap:

            current_cost, arr = heapq.heappop(heap)

            if arr == target:
                return current_cost

            if current_cost > distance[arr]:
                continue

            for i in range(len(pre)):

                length = pre[i]

                new_arr = list(arr)

                new_arr[:length] = new_arr[:length][::-1]

                new_arr = tuple(new_arr)

                new_cost = current_cost + cost[i]

                if new_arr not in distance or new_cost < distance[new_arr]:

                    distance[new_arr] = new_cost

                    heapq.heappush(heap, (new_cost, new_arr))

        return -1
