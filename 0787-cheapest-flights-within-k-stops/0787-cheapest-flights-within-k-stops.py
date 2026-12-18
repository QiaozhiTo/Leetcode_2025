class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        heap = [(0, src, 0)]
        heapq.heapify(heap)
        adj = defaultdict(list)
        minFlight = [float("inf")] * n
        for ori, to, pri in flights:
            adj[ori].append((to, pri))
        
        while heap:
            cost, node, used = heapq.heappop(heap)
            if node == dst:
                return cost
            
            if used > k or used > minFlight[node]:
                continue
            minFlight[node] = used

            for nxt, pri in adj[node]:
                heapq.heappush(heap, (cost + pri, nxt, used + 1))
        return -1
