class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        heap = [(0, src, 0)]
        heapq.heapify(heap)
        adj = defaultdict(list)
        minFlights = [float("inf")] * n

        for ori, dest, pri in flights:
            adj[ori].append((dest, pri))

        while heap:
            cost, node, used = heapq.heappop(heap)
            if node == dst:
                return cost
            if used > k or used >= minFlights[node]:
                continue
            minFlights[node] = used
            for nextdst, price in adj[node]:
                heapq.heappush(heap, (cost + price, nextdst, used + 1))
        return -1
            
