from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        net_degree = defaultdict(int)
        
        # Build directed graph and compute (out_degree - in_degree)
        for u, v in pairs:
            adj[u].append(v)
            net_degree[u] += 1
            net_degree[v] -= 1
            
        # Find the start node for the Eulerian path (default to pairs[0][0] if circuit)
        start_node = pairs[0][0]
        for node, deg in net_degree.items():
            if deg == 1:
                start_node = node
                break
                
        # Iterative Hierholzer's algorithm to avoid recursion depth limits
        path = []
        stack = [start_node]
        
        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
                
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]