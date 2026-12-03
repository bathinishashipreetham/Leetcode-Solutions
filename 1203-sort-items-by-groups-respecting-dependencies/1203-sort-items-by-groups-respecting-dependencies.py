
from collections import defaultdict, deque
class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        itemGraph = defaultdict(list)
        groupGraph = defaultdict(list)
        itemIndegree = [0] * n
        groupIndegree = [0] * m
        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1
                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1
        def topoSort(graph, indegree, size):
            queue = deque()
            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)
            result = []
            while queue:
                node = queue.popleft()
                result.append(node)
                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)
            if len(result) != size:
                return []
            return result
        groupOrder = topoSort(
            groupGraph, groupIndegree, m
        )
        if not groupOrder:
            return []
        itemOrder = topoSort(
            itemGraph, itemIndegree, n
        )
        if not itemOrder:
            return []
        groupedItems = defaultdict(list)
        for item in itemOrder:
            groupedItems[group[item]].append(item)
        answer = []
        for g in groupOrder:
            answer.extend(groupedItems[g])
        return answer