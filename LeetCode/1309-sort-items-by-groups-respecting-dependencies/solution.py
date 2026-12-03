from collections import deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        g = group[:]
        for i in range(n):
            if g[i] == -1:
                g[i] = m
                m += 1

        item_adj = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_adj = [[] for _ in range(m)]
        group_indeg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_adj[b].append(i)
                item_indeg[i] += 1
                if g[b] != g[i]:
                    group_adj[g[b]].append(g[i])
                    group_indeg[g[i]] += 1

        def topo(size, adj, indeg):
            q = deque(v for v in range(size) if indeg[v] == 0)
            order = []
            while q:
                v = q.popleft()
                order.append(v)
                for w in adj[v]:
                    indeg[w] -= 1
                    if indeg[w] == 0:
                        q.append(w)
            return order if len(order) == size else []

        item_order = topo(n, item_adj, item_indeg)
        group_order = topo(m, group_adj, group_indeg)
        if not item_order or not group_order:
            return []

        buckets = [[] for _ in range(m)]
        for item in item_order:
            buckets[g[item]].append(item)

        res = []
        for gr in group_order:
            res.extend(buckets[gr])
        return res
