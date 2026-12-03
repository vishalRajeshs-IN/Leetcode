from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. Assign each ungrouped item (-1) its own unique group ID
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # 2. Build item graph and group graph
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper function for Kahn's topological sort
        def topo_sort(graph: dict[int, list[int]], indegree: list[int], total_nodes: int) -> list[int]:
            queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            return order if len(order) == total_nodes else []

        # 3. Topologically sort items and groups independently
        item_order = topo_sort(item_graph, item_indegree, n)
        group_order = topo_sort(group_graph, group_indegree, group_id)

        if not item_order or not group_order:
            return []

        # 4. Group sorted items together, then concatenate by sorted group order
        ordered_groups = defaultdict(list)
        for item in item_order:
            ordered_groups[group[item]].append(item)

        result = []
        for grp in group_order:
            result.extend(ordered_groups[grp])

        return result