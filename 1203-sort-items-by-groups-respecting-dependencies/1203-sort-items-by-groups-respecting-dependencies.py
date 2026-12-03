from collections import defaultdict, deque


class Solution:

  def sortItems(
      self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
  ) -> list[int]:
    # 1. Assign unique group IDs to ungrouped (-1) items
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1

    # 2. Build item-level and group-level dependency graphs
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

    # 3. Helper for Kahn's topological sort
    def topological_sort(graph, indegree, total_nodes):
      queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
      order = []
      while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
          indegree[v] -= 1
          if indegree[v] == 0:
            queue.append(v)
      return order if len(order) == total_nodes else []

    item_order = topological_sort(item_graph, item_indegree, n)
    group_order = topological_sort(group_graph, group_indegree, group_id)

    if not item_order or not group_order:
      return []

    # 4. Group sorted items together and concatenate in sorted group order
    ordered_groups = defaultdict(list)
    for item in item_order:
      ordered_groups[group[item]].append(item)

    result = []
    for g in group_order:
      result.extend(ordered_groups[g])

    return result