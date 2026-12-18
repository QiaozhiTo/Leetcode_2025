class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [1] * n
    def find(self,n):
        res = n
        while res != self.par[res]:
            self.par[res] = self.par[self.par[res]]
            res = self.par[res]
        return res
    
    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)
        if p1 == p2:
            return False
        if self.rank[p1] >= self.rank[p2]:
            self.rank[p1]+= self.rank[p2]
            self.par[p2] = p1
        else:
            self.rank[p2] += self.rank[p1]
            self.par[p1] = p2
        return True

class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        uf = UnionFind(len(accounts))
        emailToAcc = {}

        for i, acc in enumerate(accounts):
            for e in acc[1:]:
                if e in emailToAcc:
                    uf.union(i, emailToAcc[e])
                else:
                    emailToAcc[e] = i

        emailGroups = defaultdict(list)
        for e, i in emailToAcc.items():
            leader = uf.find(i)
            emailGroups[leader].append(e)
        
        res = []
        for i, emails in emailGroups.items():
            name = accounts[i][0]
            res.append([name] + sorted(emails))
        return res