class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        # bfs
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        q = deque()
        visit = set()
        fresh, time = 0, 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c))
                if grid[r][c] == 1:
                    fresh += 1
        
        while q and fresh > 0:
            for _ in range(len(q)):
                row, col = q.popleft()
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if nr < 0 or nr == rows or nc < 0 or nc == cols or grid[nr][nc] != 1 or (nr, nc) in visit:
                        continue
                    q.append((nr, nc))
                    visit.add((nr, nc))
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1
