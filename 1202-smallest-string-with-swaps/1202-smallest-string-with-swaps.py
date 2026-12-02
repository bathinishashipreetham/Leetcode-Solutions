class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n = len(s)
        parent = list(range(n))
        rank = [0] * n
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x, y):
            root_x = find(x)
            root_y = find(y)
            if root_x == root_y:
                return
            if rank[root_x] < rank[root_y]:
                root_x, root_y = root_y, root_x
            parent[root_y] = root_x
            if rank[root_x] == rank[root_y]:
                rank[root_x] += 1
        for a, b in pairs:
            union(a, b)
        from collections import defaultdict
        groups = defaultdict(list)
        for i in range(n):
            root = find(i)
            groups[root].append(s[i])
        for root in groups:
            groups[root].sort(reverse=True)
        result = []
        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())
        return ''.join(result)