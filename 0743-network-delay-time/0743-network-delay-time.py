class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        heap= [(0, k)]
        heapq.heapify(heap)
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))
        visit = set()

        time = 0
        while heap:
            t, src = heapq.heappop(heap)
            if src in visit:
                continue
            time = t
            visit.add(src)
            for nxt, t2 in adj[src]:
                heapq.heappush(heap, (t + t2, nxt))
        return time if len(visit) == n else -1
