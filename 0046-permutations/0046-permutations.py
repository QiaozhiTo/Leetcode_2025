class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []

        def dfs(nums, cur, pick):
            if len(cur) == len(nums):
                res.append(cur[:])
                return 
            for i in range(len(nums)):
                if not pick[i]:
                    cur.append(nums[i])
                    pick[i] = True
                    dfs(nums, cur, pick)
                    cur.pop()
                    pick[i] = False
        dfs(nums, [], [False]*len(nums))
        return res