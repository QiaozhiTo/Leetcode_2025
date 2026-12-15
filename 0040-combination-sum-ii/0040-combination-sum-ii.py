class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = set()
        def dfs(i, cur, total):
            if total == target:
                res.add(tuple(cur))
                return
            if i >= len(candidates) or total > target:
                return 


            cur.append(candidates[i])
            dfs(i + 1, cur, total + candidates[i])
            cur.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i = i + 1
            dfs(i + 1, cur, total)
        dfs(0, [], 0)
        return list(l for l in res)