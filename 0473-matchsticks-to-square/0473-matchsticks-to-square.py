class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        matchsticks.sort(reverse = True)
        target = sum(matchsticks) // 4

        if sum(matchsticks) % 4 != 0:
            return False

        sides = [0] * 4
        def dfs(i):
            if i == len(matchsticks):
                # 剪枝后能确保每个变都不会超过target，所以当遍历完全部stick就可以return true
                return True
                # return sides[0] == sides[1] == sides[2] == sides[3]
            for side in range(4):
                #剪枝
                if sides[side] + matchsticks[i] > target:
                    continue
                sides[side] += matchsticks[i]
                if dfs(i + 1):
                    return True
                sides[side] -= matchsticks[i]
                
            return False
        return dfs(0)