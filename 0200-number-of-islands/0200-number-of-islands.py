#dfs
# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:

# bfs       
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        rows, cols = len(grid), len(grid[0])
        island = 0

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            grid[r][c] = "0"
            
            while q:
                r, c = q.popleft()
                for nr, nc in directions:
                    row, col = r + nr, c + nc
                    if row < 0 or row == rows or col < 0 or col == cols or grid[row][col] == "0":
                        continue
                    q.append((row, col))
                    grid[row][col] = "0"

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    bfs(r, c)
                    island += 1
        return island