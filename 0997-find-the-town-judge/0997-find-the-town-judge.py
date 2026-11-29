class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        delta= defaultdict(int)
        for src, target in trust:
            delta[src] -= 1
            delta[target] += 1
        
        for i in range(1, n + 1):
            if delta[i] == n - 1:
                return i 
        return -1


# why not use delta = {} to create dictionary?
# 第一次遇到某个 src 时,它还不在字典里:
# 普通 {}:读取不存在的 key 直接报 KeyError。
# defaultdict(int):读取不存在的 key 时自动创建,值为 int() 即 0,于是变成 0 - 1 = -1。