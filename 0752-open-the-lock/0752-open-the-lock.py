class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        if "0000" in deadends:
            return -1

        visit = set(deadends)
        visit.add("0000")
        q = deque([("0000", 0)])

        def children(lock):
            res = []
            for i in range(len(lock)):
                digit = str((int(lock[i]) + 1 ) % 10) 
                res.append(lock[:i] + digit + lock[i + 1:])
                digit = str((int(lock[i]) - 1 + 10)% 10)
                res.append(lock[:i] + digit + lock[i + 1:])
            return res

        while q:
            lock, turn = q.popleft()
            if lock == target:
                return turn
            for child in children(lock):
                if child not in visit:
                    q.append((child, turn + 1))
                    visit.add(child)
        return -1

                    