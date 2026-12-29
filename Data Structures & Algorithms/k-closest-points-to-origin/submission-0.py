class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        result = []
        heap = []

        for x,y in points:
            distance = x*x + y*y

            if len(heap) < k:
                heapq.heappush(heap,(-distance,x,y))
            else:
                heapq.heappushpop(heap,(-distance,x,y))
        for distance, x, y in heap:
            result.append([x,y])
        return result