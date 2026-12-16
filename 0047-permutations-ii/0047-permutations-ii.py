class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        res = []
        perm = []
        cnt = Counter(nums)

        def dfs():
            if len(perm) == len(nums):
                res.append(perm[:])
                return 
            for key in cnt.keys():
                if cnt[key] > 0:
                    perm.append(key)
                    cnt[key] -= 1
                    dfs()
                    perm.pop()
                    cnt[key] += 1
        dfs()
        return res


        