class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        heap = [(0, k)]
        heapq.heapify(heap)
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))
        
        visit = set()
        while heap:
            t, src = heapq.heappop(heap)
            if src in visit:
                continue
            
            visit.add(src)
            if len(visit) == n:
                return t
            for nei, t2 in adj[src]:
                if nei not in visit:
                    heapq.heappush(heap, (t + t2, nei))
        return -1

