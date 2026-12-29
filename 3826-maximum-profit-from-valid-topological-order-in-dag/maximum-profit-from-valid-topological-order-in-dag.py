import numpy as np
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pred = [0] * n
        for u, v in edges:
            pred[v] |= 1 << u
        size = 1 << n
        pc = np.zeros(size, dtype=np.int8)
        for b in range(n):
            pc[1 << b: 1 << (b + 1)] = pc[: 1 << b] + 1
        order = np.argsort(pc, kind="stable")
        bounds = np.concatenate(([0], np.cumsum(np.bincount(pc, minlength=n + 1))))
        NEG = -(1 << 60)
        dp = np.full(size, NEG, dtype=np.int64)
        dp[0] = 0
        for k in range(1, n + 1):
            layer = order[bounds[k]: bounds[k + 1]]
            best = np.full(layer.shape[0], NEG, dtype=np.int64)
            for v in range(n):
                bit = 1 << v
                has = (layer & bit) != 0
                prev = layer[has] ^ bit
                ok = (prev & pred[v]) == pred[v]
                cand = np.where(ok, dp[prev] + score[v] * k, NEG)
                best[has] = np.maximum(best[has], cand)
            dp[layer] = best
        return int(dp[size - 1])