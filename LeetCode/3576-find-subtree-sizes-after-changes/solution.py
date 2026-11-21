class Solution(object):
    def findSubtreeSizes(self, parent, s):
        """
        :type parent: List[int]
        :type s: str
        :rtype: List[int]
        """

        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)

        new_parent = parent[:]
        last = [-1] * 26      # most recent node on current path per letter
        order = []            # preorder

        # iterative DFS: (node, state); state 0 = enter, 1 = exit
        stack = [(0, 0)]
        saved = {}            # node -> previous last[letter] to restore on exit
        while stack:
            node, state = stack.pop()
            c = ord(s[node]) - 97
            if state == 0:
                order.append(node)
                if last[c] != -1:
                    new_parent[node] = last[c]
                saved[node] = last[c]
                last[c] = node
                stack.append((node, 1))
                for ch in children[node]:
                    stack.append((ch, 0))
            else:
                last[c] = saved[node]

        size = [1] * n
        for node in reversed(order):
            if node != 0:
                size[new_parent[node]] += size[node]
        return size
