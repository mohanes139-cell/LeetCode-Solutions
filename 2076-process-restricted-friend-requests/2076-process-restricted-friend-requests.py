class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        
        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])  # Path compression
            return parent[i]
        
        result = []
        
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            
            # Already in the same friend group
            if root_u == root_v:
                result.append(True)
                continue
            
            # Check if merging root_u and root_v violates any restriction
            can_connect = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_connect = False
                    break
            
            if can_connect:
                parent[root_u] = root_v  # Union
                result.append(True)
            else:
                result.append(False)
                
        return result