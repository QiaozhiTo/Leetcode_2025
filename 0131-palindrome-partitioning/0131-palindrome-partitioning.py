class Solution:
    def partition(self, s: str) -> list[list[str]]:
        def isPali(l, r, s):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        
        res, cur = [], []
        def dfs(i):
            if i >= len(s):
                res.append(cur[:])
                return
            for j in range(i, len(s)):
                if isPali(i, j, s):
                    cur.append(s[i : j + 1])
                    dfs(j + 1)
                    cur.pop()
        dfs(0)
        return res