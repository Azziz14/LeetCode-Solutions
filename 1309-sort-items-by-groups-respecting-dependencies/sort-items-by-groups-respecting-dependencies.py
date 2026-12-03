from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * total_groups
        group_edges = set()

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group and (prev_group, curr_group) not in group_edges:
                    group_edges.add((prev_group, curr_group))
                    group_graph[prev_group].append(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(num_nodes: int, graph: dict[int, list[int]], indegree: list[int]) -> list[int]:
            queue = deque([i for i in range(num_nodes) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)
            return order if len(order) == num_nodes else []

        sorted_groups = topo_sort(total_groups, group_graph, group_indegree)
        if not sorted_groups:
            return []

        sorted_items = topo_sort(n, item_graph, item_indegree)
        if not sorted_items:
            return []

        grouped_items = defaultdict(list)
        for item in sorted_items:
            grouped_items[group[item]].append(item)

        result = []
        for g in sorted_groups:
            result.extend(grouped_items[g])

        return result