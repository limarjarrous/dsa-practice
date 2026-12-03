class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        
        item_adj = defaultdict(list)
        item_indegree = [0] * n

        group_adj = defaultdict(set)
        group_indegree = [0] * m

        for curr in range(n):
            for prev in beforeItems[curr]:
                if group[prev] == group[curr]:
                    item_adj[prev].append(curr)
                    item_indegree[curr] += 1
                else:
                    if group[curr] not in group_adj[group[prev]]:
                        group_adj[group[prev]].add(group[curr])
                        group_indegree[group[curr]] += 1
        
        def topo_sort(total_nodes, adj, indegree):
            q = deque([i for i in range(total_nodes) if indegree[i] == 0])
            order = []

            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == total_nodes else []

        sorted_groups = topo_sort(m, group_adj, group_indegree)
        if not sorted_groups:
            return []
        
        sorted_items = topo_sort(n, item_adj, item_indegree)
        if not sorted_items:
            return []


        items_by_group = defaultdict(list)
        for item in sorted_items:
            items_by_group[group[item]].append(item)

        res = []
        for g in sorted_groups:
            res.extend(items_by_group[g])
        return res