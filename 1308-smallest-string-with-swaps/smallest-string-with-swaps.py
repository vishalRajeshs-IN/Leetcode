from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])  # Path compression
            return parent[i]
            
        def union(i: int, j: int) -> None:
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j
                
        # Group connected indices
        for a, b in pairs:
            union(a, b)
            
        # Collect indices and characters for each connected component
        comp_indices = defaultdict(list)
        comp_chars = defaultdict(list)
        
        for i, char in enumerate(s):
            root = find(i)
            comp_indices[root].append(i)
            comp_chars[root].append(char)
            
        # Sort characters within each component and rebuild the string
        res = [''] * n
        for root in comp_indices:
            indices = comp_indices[root]   # Already in ascending order
            chars = sorted(comp_chars[root])
            for idx, char in zip(indices, chars):
                res[idx] = char
                
        return "".join(res)