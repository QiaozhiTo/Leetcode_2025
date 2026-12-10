class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        heap = [(0, k)]
        heapq.heapify(heap)
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append([v, w])
        visit = set()
        t = 0
        while heap:
            time, src = heapq.heappop(heap)
            if src in visit:
                continue
            visit.add(src)
            t = time
            for v, w in adj[src]:
                if v not in visit:
                    heapq.heappush(heap, (time + w, v))
        return t if len(visit) == n else -1

                