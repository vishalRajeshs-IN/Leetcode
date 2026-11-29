class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        
        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]
            
        result = []
        
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            
            # Already direct or indirect friends
            if root_u == root_v:
                result.append(True)
                continue
                
            can_merge = True
            for x, y in restrictions:
                root_x, root_y = find(x), find(y)
                # Check if merging u and v connects restricted pair x and y
                if (root_u == root_x and root_v == root_y) or (root_u == root_y and root_v == root_x):
                    can_merge = False
                    break
                    
            if can_merge:
                parent[root_u] = root_v
                result.append(True)
            else:
                result.append(False)
                
        return result